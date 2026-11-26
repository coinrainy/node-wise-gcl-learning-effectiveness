"""Read-only audit of the complete frozen study before test release."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from .data import sha256, write_json
from .train import source_hashes


def audit(root):
    root = Path(root)
    config = json.loads((root / "config.json").read_text())
    frozen = json.loads((root / "frozen_manifest.json").read_text())
    assert not (root / "test_release.json").exists(), "Run this audit before test release"
    assert not list(root.glob("development/*/test.json"))
    assert not list(root.glob("confirmation/*/test.json"))
    with np.load(root / "prepared" / "graph.npz") as graph:
        assert set(graph.files) == {"x", "edge_index"}
        n = len(graph["x"])
    with np.load(root / "prepared" / "development_labels.npz") as dev:
        dev_ids = set(dev["ids"].tolist())
    splits = json.loads((root / "prepared" / "splits.json").read_text())
    test = set(splits["test"])
    assert len(test) == 2168 if config["dataset"] == "Cora" else len(test) > 0
    assert not test & dev_ids and len(test | dev_ids) == n
    assert set(r["seed"] for r in splits["splits"]) == set(config["probe_split_seeds"])
    for split in splits["splits"]:
        train, valid = set(split["train"]), set(split["validation"])
        assert not train & valid and train | valid == dev_ids
        assert len(train) == len(valid)
    rows = (json.loads((root / "development.json").read_text())["runs"] +
            json.loads((root / "confirmation.json").read_text())["runs"])
    hashes = source_hashes()
    by_seed, checked = {}, []
    for row in rows:
        run = root / row["path"]
        meta = json.loads((run / "meta.json").read_text())
        valid = json.loads((run / "validation.json").read_text())
        assert meta["source_hashes"] == hashes == frozen["source_hashes"]
        assert meta["config"] == config
        assert meta["epochs"] == config["epochs"]
        assert meta["invalid_no_negative_rows"] == 0
        assert meta["graph_sha256"] == sha256(root / "prepared" / "graph.npz")
        assert meta["relations_sha256"] == sha256(root / "prepared" / "relations.json")
        for file, record in meta["artifacts"].items():
            assert sha256(run / file) == record["sha256"]
        assert valid["embeddings_sha256"] == sha256(run / "embeddings.npz")
        assert valid["probes_sha256"] == sha256(run / "probes.pkl")
        assert valid["split_sha256"] == sha256(root / "prepared" / "splits.json")
        assert valid["evaluator_sha256"] == sha256(Path(__file__).parent / "evaluate.py")
        assert len(valid["splits"]) == len(config["probe_split_seeds"])
        assert len(valid["c_grid_results"]) == len(config["probe_split_seeds"]) * len(config["c_exponents"])
        assert {r["c"] for r in valid["c_grid_results"]} == {float(2.**e) for e in config["c_exponents"]}
        paired = (meta["initial_state_sha256"], meta["augmentation_sha256"], meta["parameters"], meta["epochs"])
        if row["seed"] in by_seed:
            assert by_seed[row["seed"]] == paired
        else:
            by_seed[row["seed"]] = paired
        with np.load(run / "embeddings.npz") as values:
            assert values["h"].shape == (n, config["hidden"])
            assert np.isfinite(values["h"]).all() and np.isfinite(values["z"]).all()
        checked.append(row["path"])
    dev_seeds, conf_seeds = set(config["development_encoder_seeds"]), set(config["confirmation_encoder_seeds"])
    assert not dev_seeds & conf_seeds
    assert len({values[0] for values in by_seed.values()}) == len(dev_seeds | conf_seeds)
    vendor = Path(__file__).resolve().parents[1] / "third_party" / "grace" / "model.py"
    data = vendor.read_bytes()
    blob_sha = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    assert blob_sha == "d9b24f610ffbaa4822f29c397e8e3899e0321982"
    result = dict(status="PASS_BEFORE_TEST", runs=len(rows), encoder_seeds=sorted(by_seed),
                  development_label_nodes=len(dev_ids), sealed_test_nodes=len(test),
                  probes_per_encoder=len(config["probe_split_seeds"]),
                  c_candidates_per_probe=len(config["c_exponents"]),
                  paired_initial_states_and_full_augmentations=True,
                  frozen_manifest_sha256=sha256(root / "frozen_manifest.json"),
                  evaluator_sha256=sha256(Path(__file__).parent / "evaluate.py"),
                  vendor_model_blob_sha1=blob_sha,
                  sealed_test_labels_opened=False, checked_runs=checked)
    write_json(root / "audit_pre_release.json", result)
    print(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True)
    args = parser.parse_args()
    audit(args.root)
