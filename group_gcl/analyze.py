"""Export auditable metrics and post-freeze mechanisms, without retraining."""
import argparse
import csv
import json
import platform
import shutil
import sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import t
from sklearn.preprocessing import normalize
from .data import write_json, sha256
from .relations import Relations, random_bags


def write_csv(path, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    keys = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=keys)
        writer.writeheader()
        writer.writerows(rows)


def uncertainty(values):
    values = np.asarray(values, dtype=float)
    n = len(values)
    sd = float(values.std(ddof=1)) if n > 1 else 0.0
    half = float(t.ppf(.975, n - 1) * sd / np.sqrt(n)) if n > 1 else 0.0
    mean = float(values.mean())
    return dict(n_encoders=n, mean=mean, encoder_sd=sd, ci95_low=mean-half, ci95_high=mean+half)


def _relation_quality(relation, labels):
    def pair_score(rows):
        values = [labels[i] == labels[j] for i, row in enumerate(rows) for j in row]
        return dict(pairs=len(values), same_class_fraction=float(np.mean(values)) if values else None)
    bags = []
    for i, row in enumerate(relation.bags):
        for members in row:
            fraction = float(np.mean(labels[members] == labels[i]))
            bags.append(dict(anchor=i, size=len(members), same_class_fraction=fraction,
                             all_false=fraction == 0, all_true=fraction == 1,
                             mixed=0 < fraction < 1, anchor_bag_count=len(row),
                             anchor_has_strong=bool(relation.strong[i]),
                             same_as_anchor_community=bool(np.all(
                                 relation.communities[members] == relation.communities[i])),
                             structure_members=len(set(members) & set(relation.structure[i])),
                             feature_members=len(set(members) & set(relation.feature[i]))))
    return dict(strong=pair_score(relation.strong),
                structure=pair_score(relation.structure), feature=pair_score(relation.feature),
                weak=pair_score([[j for bag in row for j in bag] for row in relation.bags]),
                bag_count=len(bags),
                bag_any_true_fraction=float(np.mean([not b["all_false"] for b in bags])) if bags else None,
                bag_all_false_fraction=float(np.mean([b["all_false"] for b in bags])) if bags else None,
                bag_all_true_fraction=float(np.mean([b["all_true"] for b in bags])) if bags else None,
                bag_mixed_fraction=float(np.mean([b["mixed"] for b in bags])) if bags else None,
                disclosure="Post-release only; never used to choose groups, weights, models or extension."), bags


def geometry(run, relation, labels, tau):
    with np.load(run / "embeddings.npz") as values:
        h, z = normalize(values["h"]), normalize(values["z"])
    result = {}
    for name, x in (("h", h), ("z", z)):
        for kind, rows in (("strong", relation.strong),
                           ("weak", [[j for b in row for j in b] for row in relation.bags])):
            scores = [float(x[i] @ x[j]) for i, row in enumerate(rows) for j in row]
            result[f"{name}_{kind}_mean_cosine"] = float(np.mean(scores)) if scores else None
    maxima, entropy, wrong_responsibility, top1_wrong, per_bag_prob = [], [], [], [], []
    normalized_entropy, uniform_maxima, uniform_wrong = [], [], []
    for i, row in enumerate(relation.bags):
        if not row:
            continue
        uncertain = set(relation.structure[i]) | set(relation.feature[i])
        allowed = sorted(({i} | set(relation.strong[i]) | {j for b in row for j in b} |
                         (set(range(relation.n)) - uncertain - {i})))
        scores = z[allowed] @ z[i] / tau
        log_denom = float(np.logaddexp.reduce(scores))
        for members in row:
            logits = z[members] @ z[i] / tau
            weights = np.exp(logits - np.logaddexp.reduce(logits))
            maxima.append(float(weights.max()))
            bag_entropy = float(-(weights * np.log(weights.clip(1e-30))).sum())
            entropy.append(bag_entropy)
            normalized_entropy.append(bag_entropy / np.log(len(members)))
            uniform_maxima.append(1.0 / len(members))
            uniform_wrong.append(float(np.mean(labels[members] != labels[i])))
            wrong_responsibility.append(float(weights[labels[members] != labels[i]].sum()))
            top1_wrong.append(bool(labels[members[np.argmax(weights)]] != labels[i]))
            per_bag_prob.append(float(np.exp(np.logaddexp.reduce(logits) - log_denom)))
    for key, values in (("canonical_bag_max_responsibility", maxima),
                        ("canonical_bag_entropy", entropy),
                        ("canonical_bag_wrong_responsibility", wrong_responsibility),
                        ("canonical_bag_top1_wrong_fraction", top1_wrong),
                        ("canonical_bag_probability", per_bag_prob),
                        ("canonical_bag_normalized_entropy", normalized_entropy),
                        ("canonical_bag_uniform_max_responsibility", uniform_maxima),
                        ("canonical_bag_uniform_wrong_fraction", uniform_wrong)):
        result[key] = float(np.mean(values)) if values else None
    return result


def analyze(root, output):
    root, output = Path(root), Path(output)
    if not (root / "test_release.json").exists():
        raise ValueError("Post-hoc analysis requires completed frozen test release")
    output.mkdir(parents=True, exist_ok=True)
    config = json.loads((root / "config.json").read_text())
    release = json.loads((root / "test_release.json").read_text())
    development = json.loads((root / "development.json").read_text())["runs"]
    confirmation = json.loads((root / "confirmation.json").read_text())["runs"]
    all_rows = [(r, "development") for r in development] + [(r, "confirmation") for r in confirmation]
    selected = {r["path"]: r for r in release["runs"]}
    encoders, validation_rows, grid_rows, histories, diagnostics, metas, artifacts, geometries = (
        [] for _ in range(8))
    labels = np.full(json.loads((root / "prepared" / "prepared.json").read_text())["nodes"],
                     -1, dtype=np.int64)
    for name in ("development_labels.npz", "sealed_test_labels.npz"):
        with np.load(root / "prepared" / name) as values:
            labels[values["ids"]] = values["y"]
    assert (labels >= 0).all()
    relation = Relations.load(root / "prepared" / "relations.json")
    quality, bags = _relation_quality(relation, labels)
    for seed in config["partition_seeds"]:
        randomized = Relations(relation.structure, relation.feature, relation.strong,
                               random_bags(relation.bags, seed), relation.communities)
        random_quality, random_rows = _relation_quality(randomized, labels)
        quality[f"fixed_union_random_partition_{seed}"] = random_quality
        write_csv(output / f"posthoc_random_bags_{seed}.csv", random_rows)
    write_json(output / "posthoc_relation_quality.json", quality)
    write_csv(output / "posthoc_bags.csv", bags)
    for row, stage in all_rows:
        run = root / row["path"]
        common = dict(stage=stage, label=row.get("label", row["method"]),
                      method=row["method"], seed=row["seed"],
                      strong_weight=row["strong_weight"], weak_weight=row["weak_weight"],
                      run=row["path"])
        meta = json.loads((run / "meta.json").read_text())
        valid = json.loads((run / "validation.json").read_text())
        record = dict(**common, validation_accuracy=valid["mean_accuracy"],
                      validation_split_sd=valid["split_sd"])
        if row["path"] in selected:
            test = json.loads((run / "test.json").read_text())
            record.update(test_accuracy=test["mean_accuracy"], test_split_sd=test["split_sd"])
        encoders.append(record)
        validation_rows.extend(dict(**common, **v) for v in valid["splits"])
        grid_rows.extend(dict(**common, **v) for v in valid["c_grid_results"])
        histories.extend(dict(**common, **v) for v in json.loads((run / "history.json").read_text()))
        diagnostics.extend(dict(**common, **v) for v in json.loads((run / "diagnostics.json").read_text()))
        scalar_meta = {k: v for k, v in meta.items() if not isinstance(v, (dict, list))}
        metas.append(dict(**common, **{k: v for k, v in scalar_meta.items() if k not in common}))
        for file in sorted(run.iterdir()):
            if file.is_file():
                artifacts.append(dict(path=str(file.relative_to(root)), bytes=file.stat().st_size,
                                      sha256=sha256(file)))
        if row["path"] in selected:
            geometries.append(dict(**common, **geometry(run, relation, labels, config["tau"])))
    test_rows = []
    for row in release["runs"]:
        common = {k: row[k] for k in ("path", "method", "seed", "strong_weight", "weak_weight")}
        common["label"] = row.get("label", row["method"])
        common["stage"] = "confirmation" if row["path"].startswith("confirmation/") else "development"
        test_rows.extend(dict(**common, **r) for r in json.loads((root / row["path"] / "test.json").read_text())["splits"])
    write_csv(output / "encoder_results.csv", encoders)
    write_csv(output / "validation_per_split.csv", validation_rows)
    write_csv(output / "validation_c_grid.csv", grid_rows)
    write_csv(output / "training_curves.csv", histories)
    write_csv(output / "training_diagnostics.csv", diagnostics)
    write_csv(output / "training_metadata.csv", metas)
    write_csv(output / "test_per_split.csv", test_rows)
    write_csv(output / "artifact_manifest.csv", artifacts)
    write_csv(output / "posthoc_geometry.csv", geometries)
    by_config = defaultdict(list)
    for row in encoders:
        by_config[(row["stage"], row["label"], row["strong_weight"], row["weak_weight"])].append(row)
    validation_summary, test_summary = [], []
    for (stage, label, strong, weak), rows in by_config.items():
        common = dict(stage=stage, label=label, strong_weight=strong, weak_weight=weak)
        validation_summary.append(dict(**common, **uncertainty([r["validation_accuracy"] for r in rows])))
        if all("test_accuracy" in r for r in rows):
            test_summary.append(dict(**common, **uncertainty([r["test_accuracy"] for r in rows])))
    write_csv(output / "validation_summary.csv", validation_summary)
    write_csv(output / "test_summary.csv", test_summary)
    confirmed = {r["label"]: r for r in test_summary if r["stage"] == "confirmation"}
    paired = []
    confirmed_rows = [r for r in encoders if r["stage"] == "confirmation"]
    for label in confirmed:
        if label == "weak_struct":
            continue
        differences = []
        for seed in config["confirmation_encoder_seeds"]:
            a = next(r for r in confirmed_rows if r["seed"] == seed and r["label"] == "weak_struct")
            b = next(r for r in confirmed_rows if r["seed"] == seed and r["label"] == label)
            differences.append(a["test_accuracy"] - b["test_accuracy"])
        paired.append(dict(contrast=f"weak_struct - {label}", **uncertainty(differences),
                           positive_seeds=int((np.array(differences) > 0).sum()),
                           differences_pp=json.dumps(differences)))
    write_csv(output / "paired_test_effects.csv", paired)
    baseline_effects = []
    for a_label, b_label in (("mask", "identity"), ("strong", "identity"),
                             ("strong", "mask"), ("weak_nodes", "strong"),
                             ("weak_single", "strong")):
        differences = []
        for seed in config["confirmation_encoder_seeds"]:
            a = next(r for r in confirmed_rows if r["seed"] == seed and r["label"] == a_label)
            b = next(r for r in confirmed_rows if r["seed"] == seed and r["label"] == b_label)
            differences.append(a["test_accuracy"] - b["test_accuracy"])
        baseline_effects.append(dict(contrast=f"{a_label} - {b_label}",
            **uncertainty(differences), positive_seeds=int((np.array(differences) > 0).sum()),
            differences_pp=json.dumps(differences)))
    write_csv(output / "baseline_test_effects.csv", baseline_effects)

    for file in ("config.json", "selection.json", "frozen_manifest.json", "test_release.json",
                 "development.json", "confirmation.json", "environment.json", "audit_pre_release.json"):
        shutil.copyfile(root / file, output / file)
    for file in ("prepared.json", "relation_statistics.json", "splits.json"):
        shutil.copyfile(root / "prepared" / file, output / file)
    # The relations contain only node IDs and label-free groups; publish the exact evidence.
    shutil.copyfile(root / "prepared" / "relations.json", output / "relations.json")
    texts = ["# 自动导出：固定模型的实际结果", "",
             "确认阶段每行先对十次分类求均值，再汇总五个独立编码器；SD 为编码器间样本 SD。", "",
             "| 方法 | 测试 Accuracy (%) | 编码器 SD (pp) |",
             "|---|---:|---:|"]
    for row in test_summary:
        if row["stage"] == "confirmation":
            texts.append(f'| {row["label"]} | {row["mean"]:.4f} | {row["encoder_sd"]:.4f} |')
    texts += ["", "| 配对差（结构方法减对照） | 均值 (pp) | 95% t 区间 | 胜出种子 |",
              "|---|---:|---:|---:|"]
    for row in paired:
        texts.append(f'| {row["contrast"]} | {row["mean"]:.4f} | [{row["ci95_low"]:.4f}, {row["ci95_high"]:.4f}] | {row["positive_seeds"]}/5 |')
    (output / "RESULT_TABLES.md").write_text("\n".join(texts) + "\n", encoding="utf-8")
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        rows = [r for r in test_summary if r["stage"] == "confirmation"]
        names = [r["label"] for r in rows]
        fig, axes = plt.subplots(1, 2, figsize=(15, 6), layout="constrained")
        y = np.arange(len(rows))
        axes[0].barh(y, [r["mean"] for r in rows],
                     color=["#167c80" if r["label"] == "weak_struct" else "#8394ab" for r in rows])
        axes[0].errorbar([r["mean"] for r in rows], y,
                         xerr=[r["encoder_sd"] for r in rows], fmt="none", color="#172b4d", capsize=3)
        axes[0].set_yticks(y, names)
        axes[0].invert_yaxis()
        axes[0].set_xlim(min(r["mean"]-r["encoder_sd"] for r in rows)-1, 100)
        axes[0].set_xlabel("Frozen-H test Accuracy (%) / encoder SD")
        axes[0].set_title("Five independent confirmation encoders")
        effects = [r for r in paired if not r["contrast"].endswith(("identity", "mask"))]
        e_y = np.arange(len(effects))
        means = np.array([r["mean"] for r in effects])
        error = np.array([r["ci95_high"]-r["mean"] for r in effects])
        axes[1].errorbar(means, e_y, xerr=error, fmt="o", color="#167c80", capsize=4)
        axes[1].set_yticks(e_y, [r["contrast"].replace("weak_struct - ", "") for r in effects])
        axes[1].invert_yaxis()
        axes[1].axvline(0, color="#a45e58", linewidth=1)
        axes[1].set_xlabel("Structure minus control (pp), paired 95% t interval")
        axes[1].set_title("Uncertainty across five encoders")
        for ax in axes:
            ax.spines[["top", "right"]].set_visible(False)
            ax.grid(axis="x", alpha=.2)
            ax.set_axisbelow(True)
        fig.savefig(output / "confirmation.png", dpi=180)
        plt.close(fig)
    except ImportError:
        pass
    write_json(output / "export_manifest.json",
        dict(root=str(root.resolve()), python=sys.version, platform=platform.platform(),
             analysis_source_sha256=sha256(__file__),
             frozen_manifest_sha256=sha256(root / "frozen_manifest.json"),
             files={str(p.relative_to(output)): dict(bytes=p.stat().st_size, sha256=sha256(p))
                    for p in sorted(output.rglob("*")) if p.is_file() and p.name != "export_manifest.json"}))
    print("\n".join(texts), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    analyze(args.root, args.output)
