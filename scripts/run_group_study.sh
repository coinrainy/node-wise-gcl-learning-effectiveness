#!/usr/bin/env bash
set -euo pipefail
export OMP_NUM_THREADS=4
export MKL_NUM_THREADS=4
export OPENBLAS_NUM_THREADS=4
export CUBLAS_WORKSPACE_CONFIG=:4096:8
export PYTHONUNBUFFERED=1
python_bin="${GROUP_GCL_PYTHON:-/root/autodl-tmp/envs/pyg/bin/python}"
config="${1:-configs/group_weak_relations/cora.json}"
root="${2:-runs/group_weak_relations/cora}"
mkdir -p "$root"
trap 'echo $? > "$root/pipeline.exit"' EXIT
"$python_bin" -m group_gcl.environment --output "$root/environment.json"
"$python_bin" -m group_gcl.study develop --config "$config" --root "$root"
"$python_bin" -m group_gcl.study select --config "$config" --root "$root"
"$python_bin" -m group_gcl.study confirm --config "$config" --root "$root"
"$python_bin" -m group_gcl.study freeze --config "$config" --root "$root"
# Final test is deliberately a separate command after this frozen plan is reviewed.
echo "Frozen. Inspect $root/frozen_manifest.json before one-way test release."
