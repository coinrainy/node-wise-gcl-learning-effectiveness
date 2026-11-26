"""Finite development, a frozen confirmation plan, then a one-way test release."""
import argparse
import datetime
import json
from pathlib import Path
import numpy as np
from .data import prepare as prepare_data, write_json, sha256
from .relations import prepare as prepare_relations
from .train import train, source_hashes
from .evaluate import validation, final_test
from .loss import METHODS, WEAK_METHODS


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def run_name(method, seed, strong, weak):
    return f"{method}_r{strong:g}_b{weak:g}_s{seed}"


def execute(config, root, stage, method, seed, strong, weak):
    path = root / stage / run_name(method, seed, strong, weak)
    train(config, root / "prepared", path, method, seed, strong, weak)
    value = validation(path, root / "prepared", config)
    print(json.dumps(dict(stage=stage, run=path.name,
                          validation_accuracy=value["mean_accuracy"])), flush=True)
    return dict(path=str(path.relative_to(root)), method=method, seed=seed,
                strong_weight=strong, weak_weight=weak,
                validation_accuracy=value["mean_accuracy"])


def develop(config, root):
    if (root / "development.json").exists():
        return json.loads((root / "development.json").read_text())
    if not (root / "prepared" / "prepared.json").exists():
        prepare_data(config, root / "prepared")
    print(json.dumps(prepare_relations(config, root / "prepared")), flush=True)
    rows = []
    for seed in config["development_encoder_seeds"]:
        for method in METHODS:
            weights = config["weak_weights"] if method in WEAK_METHODS else [0.0]
            for weak in weights:
                rows.append(execute(config, root, "development", method, seed,
                                    config["strong_weight"], weak))
        for strong in config["strong_control_weights"]:
            rows.append(execute(config, root, "development", "strong", seed, strong, 0))
    write_json(root / "development.json", dict(created=now(), runs=rows))
    return dict(runs=rows)


def choose(config, root):
    if (root / "selection.json").exists():
        return json.loads((root / "selection.json").read_text())
    dev = json.loads((root / "development.json").read_text())["runs"]
    group_scores = {w: float(np.mean([r["validation_accuracy"] for r in dev
                    if r["method"] == "weak_struct" and r["weak_weight"] == w]))
                    for w in config["weak_weights"]}
    weak = max(config["weak_weights"], key=lambda w: (group_scores[w], -w))
    strong_scores = {w: float(np.mean([r["validation_accuracy"] for r in dev
                    if r["method"] == "strong" and r["strong_weight"] == w]))
                    for w in [config["strong_weight"]] + config["strong_control_weights"]}
    best_strong = max(strong_scores, key=lambda w: (strong_scores[w], -w))
    matched = [dict(method=m, strong_weight=config["strong_weight"],
                    weak_weight=weak if m in WEAK_METHODS else 0.0, label=m) for m in METHODS]
    if best_strong != config["strong_weight"]:
        matched.append(dict(method="strong", strong_weight=best_strong, weak_weight=0.0,
                            label="strong_tuned"))
    alternative_choices = {}
    for method in WEAK_METHODS:
        scores = {w: float(np.mean([r["validation_accuracy"] for r in dev
                                   if r["method"] == method and r["weak_weight"] == w]))
                  for w in config["weak_weights"]}
        alternative_choices[method] = dict(scores=scores, selected=max(scores,
                                                   key=lambda w: (scores[w], -w)))
    for method, choice in alternative_choices.items():
        if choice["selected"] != weak:
            matched.append(dict(method=method, strong_weight=config["strong_weight"],
                                weak_weight=choice["selected"], label=f"{method}_tuned"))
    result = dict(created=now(), basis="Development validation only; no test output exists.",
                  common_weak_weight=weak, group_validation_scores=group_scores,
                  strong_validation_scores=strong_scores, best_strong_weight=best_strong,
                  alternative_weight_choices=alternative_choices,
                  confirmation_variants=matched,
                  confirmation_seeds=config["confirmation_encoder_seeds"],
                  source_hashes=source_hashes(), config=config)
    write_json(root / "selection.json", result)
    return result


def confirm(config, root):
    if (root / "confirmation.json").exists():
        return json.loads((root / "confirmation.json").read_text())
    selection = json.loads((root / "selection.json").read_text())
    assert selection["source_hashes"] == source_hashes()
    rows = []
    for seed in selection["confirmation_seeds"]:
        for variant in selection["confirmation_variants"]:
            row = execute(config, root, "confirmation", variant["method"], seed,
                          variant["strong_weight"], variant["weak_weight"])
            row["label"] = variant["label"]
            rows.append(row)
    result = dict(created=now(), runs=rows)
    write_json(root / "confirmation.json", result)
    return result


def _contrast(rows, a, b, label_key="label"):
    seeds = sorted(set(r["seed"] for r in rows))
    differences = []
    for seed in seeds:
        av = [r["validation_accuracy"] for r in rows if r["seed"] == seed and r[label_key] == a][0]
        bv = [r["validation_accuracy"] for r in rows if r["seed"] == seed and r[label_key] == b][0]
        differences.append(av - bv)
    return dict(mean_pp=float(np.mean(differences)), wins=int((np.array(differences) > 0).sum()),
                differences_pp=differences)


def freeze(config, root):
    path = root / "frozen_manifest.json"
    if path.exists():
        return json.loads(path.read_text())
    selection = json.loads((root / "selection.json").read_text())
    confirm_rows = json.loads((root / "confirmation.json").read_text())["runs"]
    contrasts = {b: _contrast(confirm_rows, "weak_struct", b) for b in
                 ("strong", "weak_single", "weak_nodes", "weak_nodes_group",
                  "weak_random", "weak_random_alt")}
    # Photo is gated on both independent-seed confirmation and development validation,
    # before any final test is released. Every required comparison must pass.
    dev = json.loads((root / "development.json").read_text())["runs"]
    matched_dev = [dict(r, label=r["method"]) for r in dev
                   if r["strong_weight"] == config["strong_weight"] and
                   (r["method"] not in WEAK_METHODS or
                    r["weak_weight"] == selection["common_weak_weight"])]
    gate = True
    dev_contrasts = {}
    for baseline in ("strong", "weak_single", "weak_random", "weak_random_alt"):
        dev_contrasts[baseline] = _contrast(matched_dev, "weak_struct", baseline)
        d, c = dev_contrasts[baseline], contrasts[baseline]
        gate &= (d["mean_pp"] >= config["photo_gate_pp"] and d["wins"] >= 2
                 and c["mean_pp"] > 0 and c["wins"] >= 3)
    if any(r["label"] == "strong_tuned" for r in confirm_rows):
        contrasts["strong_tuned"] = _contrast(confirm_rows, "weak_struct", "strong_tuned")
        gate &= contrasts["strong_tuned"]["mean_pp"] > 0 and contrasts["strong_tuned"]["wins"] >= 3
    for variant in selection["confirmation_variants"]:
        label = variant["label"]
        if label.endswith("_tuned") and label != "strong_tuned":
            contrasts[label] = _contrast(confirm_rows, "weak_struct", label)
            gate &= contrasts[label]["mean_pp"] > 0 and contrasts[label]["wins"] >= 3
    # Independent augmentation and initial-state checks are essential to the causal comparison.
    checks = []
    for rows in (matched_dev, confirm_rows):
        for seed in sorted(set(r["seed"] for r in rows)):
            metas = [json.loads((root / r["path"] / "meta.json").read_text())
                     for r in rows if r["seed"] == seed]
            for key in ("initial_state_sha256", "augmentation_sha256", "source_hashes",
                        "graph_sha256", "relations_sha256", "parameters", "epochs"):
                values = {json.dumps(m[key], sort_keys=True) for m in metas}
                if len(values) != 1:
                    raise ValueError(f"Paired control mismatch: seed {seed}, {key}")
            checks.append(dict(seed=seed, paired=True))
    records = []
    for row in matched_dev + confirm_rows:
        run = root / row["path"]
        records.append(dict(**row, hashes={f: sha256(run / f) for f in
                            ("meta.json", "embeddings.npz", "probes.pkl", "validation.json")},
                            evaluator_sha256=sha256(Path(__file__).parent / "evaluate.py")))
    result = dict(created=now(), status="FROZEN_BEFORE_TEST", source_hashes=source_hashes(),
                  selection_sha256=sha256(root / "selection.json"),
                  config_sha256=sha256(root / "config.json"),
                  splits_sha256=sha256(root / "prepared" / "splits.json"),
                  sealed_test_sha256=sha256(root / "prepared" / "sealed_test_labels.npz"),
                  photo_gate=bool(gate), confirmation_validation_contrasts=contrasts,
                  development_validation_contrasts=dev_contrasts, pairing_checks=checks,
                  runs=records,
                  rule="No method, checkpoint, hyperparameter or Photo decision changes after this freeze.")
    write_json(path, result)
    return result


def release(config, root):
    manifest = json.loads((root / "frozen_manifest.json").read_text())
    if manifest["source_hashes"] != source_hashes():
        raise ValueError("Training source differs from frozen source")
    if manifest["config_sha256"] != sha256(root / "config.json"):
        raise ValueError("Configuration changed after freeze")
    prepared = root / "prepared"
    if manifest["sealed_test_sha256"] != sha256(prepared / "sealed_test_labels.npz"):
        raise ValueError("Test labels changed")
    if manifest["splits_sha256"] != sha256(prepared / "splits.json"):
        raise ValueError("Splits changed")
    records = []
    for row in manifest["runs"]:
        run = root / row["path"]
        if sha256(run / "meta.json") != row["hashes"]["meta.json"]:
            raise ValueError("Training metadata changed")
        result = final_test(run, prepared, row)
        records.append(dict(**row, test_accuracy=result["mean_accuracy"],
                            test_split_sd=result["split_sd"]))
        print(json.dumps(dict(run=row["path"], test_accuracy=result["mean_accuracy"])), flush=True)
    write_json(root / "test_release.json", dict(created=now(),
               frozen_manifest_sha256=sha256(root / "frozen_manifest.json"), runs=records))
    return records


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["develop", "select", "confirm", "freeze", "release"])
    parser.add_argument("--config", required=True)
    parser.add_argument("--root", required=True)
    args = parser.parse_args()
    config = json.loads(Path(args.config).read_text())
    root = Path(args.root)
    root.mkdir(parents=True, exist_ok=True)
    if not (root / "config.json").exists():
        write_json(root / "config.json", config)
    elif json.loads((root / "config.json").read_text()) != config:
        raise ValueError("Do not change an existing batch configuration")
    actions = dict(develop=develop, select=choose, confirm=confirm, freeze=freeze, release=release)
    value = actions[args.stage](config, root)
    if args.stage not in ("develop", "confirm", "release"):
        print(json.dumps(value, indent=2))

