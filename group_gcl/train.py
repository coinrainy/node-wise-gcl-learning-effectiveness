"""Fixed-budget GRACE encoder training; this module never reads label artifacts."""
import argparse
import hashlib
import json
import os
import random
import time
from pathlib import Path
import numpy as np
import torch
import torch.nn.functional as F
from third_party.grace.model import Encoder, Model
from .data import sha256, write_json
from .relations import Relations
from .loss import plan, row_loss, WEAK_METHODS


def source_hashes():
    root = Path(__file__).resolve().parents[1]
    names = ["group_gcl/data.py", "group_gcl/relations.py", "group_gcl/loss.py",
             "group_gcl/train.py", "third_party/grace/model.py"]
    return {name: sha256(root / name) for name in names}


def seed_all(seed, threads=4):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    torch.set_num_threads(threads)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.benchmark = False
    torch.backends.cudnn.deterministic = True


def state_hash(model):
    digest = hashlib.sha256()
    for name, value in model.state_dict().items():
        digest.update(name.encode())
        digest.update(value.detach().cpu().numpy().tobytes())
    return digest.hexdigest()


def augment(x, edges, generator, edge_p, feature_p, digest):
    # Identical directed edge deletion and whole-feature masking semantics to GRACE.
    edge_keep_cpu = torch.rand(edges.shape[1], generator=generator) >= edge_p
    feature_keep_cpu = torch.rand(x.shape[1], generator=generator) >= feature_p
    digest.update(edge_keep_cpu.numpy().tobytes())
    digest.update(feature_keep_cpu.numpy().tobytes())
    return (x * feature_keep_cpu.to(x.device)[None, :],
            edges[:, edge_keep_cpu.to(edges.device)])


@torch.no_grad()
def representation(model, x, edges):
    model.eval()
    h = model(x, edges)
    z = F.normalize(model.projection(h), dim=1)
    return h, z


@torch.no_grad()
def diagnostics(z, event, config):
    logits = z @ z.T / config["tau"]
    logp = logits - torch.logsumexp(logits.masked_fill(~event.allowed, -torch.inf),
                                   dim=1, keepdim=True)
    n = len(z)
    anchors = torch.arange(n, device=z.device)
    values = logp[anchors[:, None, None], event.bag_ids].exp()
    values = values * event.bag_member_mask
    sums = values.sum(2)
    resp = values / sums.unsqueeze(2).clamp_min(1e-30)
    valid = event.bag_valid
    active = valid.any(1)
    def mean(t):
        return float(t.mean().cpu()) if t.numel() else None
    return dict(identity_probability=mean(logp.diag().exp()),
                weak_union_probability=mean((sums * valid).sum(1)[active]),
                weak_bag_probability=mean(sums[valid]),
                within_bag_max_responsibility=mean(resp.max(2).values[valid]),
                within_bag_entropy=mean((-(resp * resp.clamp_min(1e-30).log()).sum(2))[valid]),
                active_weak_anchors=int(active.sum()))


def train(config, prepared, output, method, seed, strong_weight=None, weak_weight=0.0,
          epochs=None):
    prepared, output = Path(prepared), Path(output)
    if (output / "meta.json").exists():
        meta = json.loads((output / "meta.json").read_text())
        if (meta["method"], meta["seed"], meta["weak_weight"], meta["strong_weight"]) != (
                method, seed, weak_weight,
                config["strong_weight"] if strong_weight is None else strong_weight):
            raise ValueError("Existing output has different settings")
        if meta["source_hashes"] != source_hashes():
            raise ValueError("Existing run uses a different training implementation")
        return meta
    output.mkdir(parents=True, exist_ok=True)
    seed_all(seed, config.get("threads", 4))
    device = torch.device(config["device"])
    with np.load(prepared / "graph.npz") as graph:
        x = torch.tensor(graph["x"], dtype=torch.float32, device=device)
        edges = torch.tensor(graph["edge_index"], dtype=torch.long, device=device)
    relation = Relations.load(prepared / "relations.json")
    events = plan(relation, method, device, config["partition_seeds"])
    strong_weight = config["strong_weight"] if strong_weight is None else strong_weight
    if strong_weight < 0 or weak_weight < 0 or strong_weight + weak_weight >= 1:
        raise ValueError("Keep strictly positive identity target mass")
    model = Model(Encoder(x.shape[1], config["hidden"], F.relu),
                  config["hidden"], config["projection_hidden"], config["tau"]).to(device)
    initial_hash = state_hash(model)
    optimizer = torch.optim.Adam(model.parameters(), lr=config["learning_rate"],
                                 weight_decay=config["weight_decay"])
    generator = torch.Generator(device="cpu").manual_seed(seed + 1000003)
    digest = hashlib.sha256()
    steps = config["epochs"] if epochs is None else epochs
    history, snapshots = [], []
    if device.type == "cuda":
        torch.cuda.reset_peak_memory_stats(device)
        torch.cuda.synchronize(device)
    started = time.perf_counter()
    h, z = representation(model, x, edges)
    snapshots.append(dict(epoch=0, **diagnostics(z, events, config)))
    for epoch in range(1, steps + 1):
        model.train()
        optimizer.zero_grad(set_to_none=True)
        views = [augment(x, edges, generator, ep, fp, digest) for ep, fp in
                 zip(config["edge_drop"], config["feature_drop"])]
        embeddings = [F.normalize(model.projection(model(vx, ve)), dim=1) for vx, ve in views]
        logits = embeddings[0] @ embeddings[1].T / config["tau"]
        loss_a = row_loss(logits, events, method, strong_weight, weak_weight)
        loss_b = row_loss(logits.T, events, method, strong_weight, weak_weight)
        valid = events.negatives > 0
        loss = (loss_a[valid].mean() + loss_b[valid].mean()) / 2
        if not torch.isfinite(loss):
            raise FloatingPointError(f"Non-finite loss at epoch {epoch}")
        loss.backward()
        grad_norm = torch.nn.utils.clip_grad_norm_(model.parameters(), float("inf"))
        if not torch.isfinite(grad_norm):
            raise FloatingPointError(f"Non-finite gradient at epoch {epoch}")
        optimizer.step()
        history.append(dict(epoch=epoch, loss=float(loss.detach().cpu()),
                            gradient_norm=float(grad_norm.detach().cpu())))
        if epoch in {50, steps}:
            h, z = representation(model, x, edges)
            snapshots.append(dict(epoch=epoch, **diagnostics(z, events, config)))
    h, z = representation(model, x, edges)
    if device.type == "cuda":
        torch.cuda.synchronize(device)
    elapsed = time.perf_counter() - started
    np.savez_compressed(output / "embeddings.npz", h=h.cpu().numpy(), z=z.cpu().numpy())
    torch.save(dict(model=model.state_dict(), config=config, method=method, seed=seed,
                    strong_weight=strong_weight, weak_weight=weak_weight), output / "checkpoint.pt")
    write_json(output / "history.json", history)
    write_json(output / "diagnostics.json", snapshots)
    meta = dict(method=method, seed=seed, epochs=steps, strong_weight=strong_weight,
                weak_weight=weak_weight, config=config, training_seconds=elapsed,
                source_commit=os.environ.get("GROUP_GCL_COMMIT", "unrecorded"),
                source_hashes=source_hashes(), initial_state_sha256=initial_hash,
                augmentation_sha256=digest.hexdigest(),
                graph_sha256=sha256(prepared / "graph.npz"),
                relations_sha256=sha256(prepared / "relations.json"),
                allowed_keys_mean=float(events.allowed.sum(1).float().mean().cpu()),
                shared_actual_negatives_mean=float(events.negatives.float().mean().cpu()),
                invalid_no_negative_rows=int((~valid).sum()),
                parameters=sum(p.numel() for p in model.parameters()),
                final_loss=history[-1]["loss"],
                max_gpu_memory_bytes=torch.cuda.max_memory_allocated(device) if device.type == "cuda" else None,
                artifacts={f: dict(sha256=sha256(output / f), bytes=(output / f).stat().st_size)
                           for f in ("embeddings.npz", "checkpoint.pt", "history.json", "diagnostics.json")})
    write_json(output / "meta.json", meta)
    print(json.dumps({k: meta[k] for k in ("method", "seed", "weak_weight", "strong_weight",
                                          "final_loss", "training_seconds")}), flush=True)
    return meta


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--prepared", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--method", required=True)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--strong-weight", type=float)
    parser.add_argument("--weak-weight", type=float, default=0)
    parser.add_argument("--epochs", type=int)
    args = parser.parse_args()
    train(json.loads(Path(args.config).read_text()), args.prepared, args.output, args.method,
          args.seed, args.strong_weight, args.weak_weight, args.epochs)

