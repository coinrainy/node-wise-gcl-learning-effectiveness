"""Prepare label-free training input and a disjoint, sealed outer holdout."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from sklearn.model_selection import train_test_split


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, obj):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def outer_holdout(labels, seed):
    ids = np.arange(len(labels))
    # Exact integer counts keep train and validation equal: Cora 270/270/2168.
    development_count = 2 * (len(labels) // 10)
    dev, test = train_test_split(ids, train_size=development_count, stratify=labels,
                                random_state=seed)
    return np.sort(dev), np.sort(test)


def prepare(config, output):
    from torch_geometric.datasets import Planetoid, Amazon
    from torch_geometric.transforms import NormalizeFeatures
    output = Path(output)
    if (output / "prepared.json").exists():
        raise FileExistsError("Prepared data already exists; reuse instead of replacing the split.")
    output.mkdir(parents=True, exist_ok=True)
    name = config["dataset"]
    if name in ("Cora", "CiteSeer", "PubMed"):
        dataset = Planetoid(config["data_root"], name, transform=NormalizeFeatures())
    elif name == "Photo":
        dataset = Amazon(config["amazon_root"], "Photo", transform=NormalizeFeatures())
    else:
        raise ValueError(name)
    graph = dataset[0]
    # The pretraining artifact deliberately has no y, class count, or split labels.
    np.savez_compressed(output / "graph.npz", x=graph.x.numpy(), edge_index=graph.edge_index.numpy())
    labels = graph.y.numpy()
    ids = np.arange(len(labels))
    dev, test = outer_holdout(labels, config["outer_split_seed"])
    np.savez_compressed(output / "development_labels.npz", ids=dev, y=labels[dev])
    np.savez_compressed(output / "sealed_test_labels.npz", ids=test, y=labels[test])
    split_records = []
    for seed in config["probe_split_seeds"]:
        train, valid = train_test_split(dev, test_size=0.5, stratify=labels[dev], random_state=seed)
        train, valid = np.sort(train), np.sort(valid)
        assert not set(train) & set(valid)
        assert not set(dev) & set(test)
        assert len(train) + len(valid) + len(test) == len(ids)
        split_records.append(dict(seed=seed, train=train.tolist(), validation=valid.tolist()))
    write_json(output / "splits.json", dict(outer_seed=config["outer_split_seed"],
                                          test=test.tolist(), splits=split_records))
    metadata = dict(dataset=name, nodes=len(ids), features=graph.x.shape[1],
                    directed_edges=graph.edge_index.shape[1], train=len(train),
                    validation=len(valid), test=len(test),
                    hashes={f: sha256(output / f) for f in ("graph.npz", "splits.json",
                              "development_labels.npz", "sealed_test_labels.npz")},
                    boundary="Training and relation construction read graph.npz only.")
    write_json(output / "prepared.json", metadata)
    return metadata


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    print(json.dumps(prepare(json.loads(Path(args.config).read_text()), args.output), indent=2))
