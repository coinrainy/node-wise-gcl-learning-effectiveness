"""Frozen GRACE-style OVR/liblinear probe with separate validation-only selection."""
import json
import pickle
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.multiclass import OneVsRestClassifier
from sklearn.preprocessing import normalize
from sklearn.metrics import accuracy_score
from .data import sha256, write_json


def validation(run, prepared, config):
    run, prepared = Path(run), Path(prepared)
    destination = run / "validation.json"
    if destination.exists():
        existing = json.loads(destination.read_text())
        assert existing["embeddings_sha256"] == sha256(run / "embeddings.npz")
        return existing
    with np.load(run / "embeddings.npz") as values:
        x = normalize(values["h"], norm="l2")
    # Only the small development label file is opened; no test labels are loaded.
    with np.load(prepared / "development_labels.npz") as values:
        ids, labels = values["ids"], values["y"]
    label_lookup = np.full(len(x), -1, dtype=np.int64)
    label_lookup[ids] = labels
    classes = int(labels.max()) + 1
    onehot = np.eye(classes, dtype=np.int64)
    splits = json.loads((prepared / "splits.json").read_text())["splits"]
    results, all_c, probes = [], [], {}
    for split in splits:
        train, valid = np.array(split["train"]), np.array(split["validation"])
        assert (label_lookup[train] >= 0).all() and (label_lookup[valid] >= 0).all()
        y_train, y_valid = onehot[label_lookup[train]], onehot[label_lookup[valid]]
        best_score, best_model, best_c, best_accuracy = -1, None, None, None
        for exponent in config["c_exponents"]:
            c = float(2.0 ** exponent)
            clf = OneVsRestClassifier(LogisticRegression(solver="liblinear", C=c,
                    random_state=split["seed"], max_iter=1000), n_jobs=1)
            clf.fit(x[train], y_train)
            score = accuracy_score(y_valid, clf.predict(x[valid]))
            acc = accuracy_score(label_lookup[valid], clf.predict_proba(x[valid]).argmax(axis=1))
            all_c.append(dict(split_seed=split["seed"], c=c, subset_accuracy=100 * score,
                              argmax_accuracy=100 * acc))
            if score > best_score:  # Fixed ascending-C tie break.
                best_score, best_model, best_c, best_accuracy = score, clf, c, acc
        probes[split["seed"]] = best_model
        results.append(dict(split_seed=split["seed"], c=best_c,
                            validation_subset_accuracy=100 * best_score,
                            validation_accuracy=100 * best_accuracy))
    with (run / "probes.pkl").open("wb") as handle:
        pickle.dump(probes, handle)
    result = dict(mean_accuracy=float(np.mean([r["validation_accuracy"] for r in results])),
                  split_sd=float(np.std([r["validation_accuracy"] for r in results], ddof=1)) if len(results) > 1 else 0.0,
                  splits=results, c_grid_results=all_c,
                  embeddings_sha256=sha256(run / "embeddings.npz"),
                  probes_sha256=sha256(run / "probes.pkl"),
                  evaluator_sha256=sha256(__file__),
                  split_sha256=sha256(prepared / "splits.json"))
    write_json(destination, result)
    return result


def final_test(run, prepared, frozen_record):
    run, prepared = Path(run), Path(prepared)
    for name in ("embeddings.npz", "probes.pkl", "validation.json"):
        if sha256(run / name) != frozen_record["hashes"][name]:
            raise ValueError(f"Frozen artifact changed: {run / name}")
    if frozen_record["evaluator_sha256"] != sha256(__file__):
        raise ValueError("Evaluator changed after freeze")
    destination = run / "test.json"
    if destination.exists():
        return json.loads(destination.read_text())
    with np.load(run / "embeddings.npz") as values:
        x = normalize(values["h"], norm="l2")
    with np.load(prepared / "sealed_test_labels.npz") as values:
        test, labels = values["ids"], values["y"]
    with (run / "probes.pkl").open("rb") as handle:
        probes = pickle.load(handle)
    rows, predictions = [], {}
    selected = json.loads((run / "validation.json").read_text())["splits"]
    for record in selected:
        seed = record["split_seed"]
        pred = probes[seed].predict_proba(x[test]).argmax(axis=1)
        predictions[str(seed)] = pred
        rows.append(dict(split_seed=seed, c=record["c"],
                         accuracy=100 * accuracy_score(labels, pred)))
    np.savez_compressed(run / "test_predictions.npz", test_ids=test, **predictions)
    result = dict(mean_accuracy=float(np.mean([r["accuracy"] for r in rows])),
                  split_sd=float(np.std([r["accuracy"] for r in rows], ddof=1)),
                  splits=rows, test_labels_sha256=sha256(prepared / "sealed_test_labels.npz"),
                  predictions_sha256=sha256(run / "test_predictions.npz"))
    write_json(destination, result)
    return result

