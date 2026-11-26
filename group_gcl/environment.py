"""Record the actual remote runtime without datasets or labels."""
import argparse
import os
import platform
import sys
import importlib.metadata
import torch
from .data import write_json

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--output", required=True)
    args = p.parse_args()
    packages = ["torch", "torch-geometric", "numpy", "scipy", "scikit-learn",
                "networkx", "pytest", "matplotlib", "torch-scatter", "torch-sparse"]
    versions = {}
    for package in packages:
        try:
            versions[package] = importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:
            versions[package] = None
    write_json(args.output, dict(python=sys.version, executable=sys.executable,
        platform=platform.platform(), packages=versions, cuda=torch.version.cuda,
        gpu=torch.cuda.get_device_name(0) if torch.cuda.is_available() else None,
        source_commit=os.environ.get("GROUP_GCL_COMMIT"),
        cublas_workspace_config=os.environ.get("CUBLAS_WORKSPACE_CONFIG"),
        determinism="Paired initial states and complete augmentation sequences verified by hashes; "
                    "PyG CUDA scatter reductions are not claimed bitwise deterministic."))
