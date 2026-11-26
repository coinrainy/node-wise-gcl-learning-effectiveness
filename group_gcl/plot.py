"""Render scientific result figures directly from exported metric tables."""
import argparse
import csv
import json
from pathlib import Path
import numpy as np
from .data import sha256, write_json


def render_confirmation(results):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    results = Path(results)
    with (results / "test_summary.csv").open(encoding="utf-8") as handle:
        rows = [r for r in csv.DictReader(handle) if r["stage"] == "confirmation"]
    with (results / "paired_test_effects.csv").open(encoding="utf-8") as handle:
        effects = [r for r in csv.DictReader(handle)
                   if not r["contrast"].endswith(("identity", "mask"))]
    means = np.array([float(r["mean"]) for r in rows])
    sds = np.array([float(r["encoder_sd"]) for r in rows])
    y = np.arange(len(rows))
    fig, axes = plt.subplots(1, 2, figsize=(15, 6), layout="constrained")
    colors = ["#167c80" if r["label"] == "weak_struct" else "#8394ab" for r in rows]
    axes[0].errorbar(means, y, xerr=sds, fmt="none", color="#172b4d", capsize=3, linewidth=1.3)
    axes[0].scatter(means, y, c=colors, s=40, zorder=3)
    axes[0].set_yticks(y, [r["label"] for r in rows])
    axes[0].invert_yaxis()
    axes[0].set_xlim(float((means-sds).min()-.15), float((means+sds).max()+.15))
    axes[0].set_xlabel("Frozen-H test Accuracy (%) / encoder SD")
    axes[0].set_title("Cora: five independent confirmation encoders")
    e_y = np.arange(len(effects))
    e_means = np.array([float(r["mean"]) for r in effects])
    e_error = np.array([float(r["ci95_high"])-float(r["mean"]) for r in effects])
    axes[1].errorbar(e_means, e_y, xerr=e_error, fmt="o", color="#167c80", capsize=4)
    axes[1].set_yticks(e_y, [r["contrast"].replace("weak_struct - ", "") for r in effects])
    axes[1].invert_yaxis()
    axes[1].axvline(0, color="#a45e58", linewidth=1)
    axes[1].set_xlabel("Structure minus control (pp), paired 95% t interval")
    axes[1].set_title("Paired effects across five encoders")
    for axis in axes:
        axis.spines[["top", "right"]].set_visible(False)
        axis.grid(axis="x", alpha=.2)
        axis.set_axisbelow(True)
    fig.savefig(results / "confirmation.png", dpi=180)
    plt.close(fig)
    manifest_path = results / "export_manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text())
        manifest["plot_source_sha256"] = sha256(__file__)
        image = results / "confirmation.png"
        manifest["files"]["confirmation.png"] = dict(bytes=image.stat().st_size, sha256=sha256(image))
        write_json(manifest_path, manifest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", required=True)
    args = parser.parse_args()
    render_confirmation(args.results)
