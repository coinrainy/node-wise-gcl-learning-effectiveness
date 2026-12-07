"""No model, labels or splits. Audit group pairing using fixed graph inputs.

Usage: python research/diagnostics/local_group_pairing.py path/to/file.npz [...]
Requires NumPy and SciPy. Only numeric CSR arrays named adj_* and attr_* are read.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import connected_components


SEEDS = (7, 23, 61)
SIZE = 8
HALF = SIZE // 2
EPS = 1e-8


def load_graph(path):
    def csr(z, key):
        mat = sparse.csr_matrix(
            tuple(z[f"{key}_{s}"] for s in ("data", "indices", "indptr")),
            shape=tuple(z[f"{key}_shape"]),
        )
        mat.sum_duplicates()
        mat.eliminate_zeros()
        return mat

    with np.load(path, allow_pickle=False) as z:
        adj, x = csr(z, "adj"), csr(z, "attr")
    adj = adj.maximum(adj.T).tocsr()
    adj.setdiag(0)
    adj.eliminate_zeros()
    _, component = connected_components(adj, directed=False)
    starts = np.flatnonzero(np.bincount(component)[component] >= SIZE)
    degree, nonzeros = np.diff(adj.indptr), np.diff(x.indptr)
    cheap = np.log1p(np.column_stack((degree, nonzeros)))
    cheap = (cheap - cheap.mean(0)) / np.maximum(cheap.std(0), 1e-10)
    x = x.toarray().astype(np.float32)
    x /= np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-10)
    return adj, starts, x, cheap


def patch(adj, start, rng):
    # Breadth-first exploration; random neighbor order resolves ties.
    nodes, seen = [int(start)], {int(start)}
    for u in nodes:
        neighbors = adj.indices[adj.indptr[u]:adj.indptr[u + 1]]
        for v in rng.permutation(neighbors):
            v = int(v)
            if v not in seen:
                seen.add(v)
                nodes.append(v)
                if len(nodes) == SIZE:
                    return rng.permutation(nodes)
    raise ValueError("Start component is too small")


def draw(adj, starts, rng, n):
    episodes = []
    attempts = 0
    while len(episodes) < n and attempts < n * 100:
        attempts += 1
        a, b = (patch(adj, u, rng) for u in rng.choice(starts, 2, replace=False))
        if not set(a).isdisjoint(b):
            continue
        episodes.append(np.stack([a, b]))
    if len(episodes) != n:
        raise ValueError("Unable to sample enough disjoint patches")
    return np.asarray(episodes), attempts


def win(v):
    return (v > EPS).astype(float) + 0.5 * (np.abs(v) <= EPS)


def score(x, episodes, other=None, ref_ids=None):
    # Query members are positions 0:4. Each compares with two 4-member supports.
    # Use all 16 pairs of held-out queries. Each episode has equal total weight.
    totals = np.zeros(6)
    for begin in range(0, len(episodes), 32):
        block = episodes[begin:begin + 32]
        q = x[block[:, :, :HALF]].astype(np.float64)
        s = (x if other is None else other)[block[:, :, HALF:]].astype(np.float64)
        if ref_ids is not None:
            # Drop a reference position if either mapping uses one of this episode's
            # 16 nodes. Both true and permuted maps use exactly the same positions.
            exclude = np.any(block.reshape(len(block), -1, 1, 1) ==
                             ref_ids[None, None, :, :], axis=(1, 3))
            keep = (~exclude)[:, None, None, :]
            for views in (q, s):
                views -= (views * keep).sum(-1, keepdims=True) / keep.sum(-1, keepdims=True)
                views *= keep
                views /= np.maximum(np.linalg.norm(views, axis=-1, keepdims=True), 1e-10)
        support = s.mean(axis=2)
        direction = support[:, 0] - support[:, 1]
        m = np.einsum("bgqd,bd->bgq", q, direction)
        left, right = m[:, 0, :, None], -m[:, 1, None, :]
        joint = left + right
        midpoint = np.einsum("bd,bd->b", support.mean(axis=1), direction)[:, None, None]
        totals += np.array([
            win(joint.mean(axis=(1, 2))).sum(),
            win(joint).mean(axis=(1, 2)).sum(),
            (win(left).mean(axis=(1, 2)) + win(right).mean(axis=(1, 2))).sum() / 2,
            ((joint > EPS) & ((left < -EPS) | (right < -EPS))).mean(axis=(1, 2)).sum(),
            (joint > EPS).mean(axis=(1, 2)).sum(),
            (win(left - midpoint).mean(axis=(1, 2)) +
             win(right + midpoint).mean(axis=(1, 2))).sum() / 2,
        ])
    return dict(zip(("set_vs_set", "query_pair", "individual_query",
                     "joint_win_with_wrong_query", "strict_joint_win",
                     "individual_nearest_mean"), totals / len(episodes)))


def split_profiles(x, seed):
    # Fixed similarity profiles, with no fitted model. Each reference supplies two
    # different observed attribute panels. One column split per sampling seed.
    rng = np.random.default_rng(seed + 10000)
    cols = rng.permutation(x.shape[1])
    refs = rng.choice(len(x), size=256, replace=False)
    profiles = []
    for panel in np.array_split(cols, 2):
        a = np.ascontiguousarray(x[:, panel])
        a /= np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1e-10)
        profiles.append(a @ a[refs].T)
    p = rng.permutation(len(refs))
    return profiles[0], profiles[1], p, np.stack((refs, refs[p]), axis=1)


def run(path, n):
    adj, starts, features, cheap = load_graph(path)
    rows = []
    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        episodes, attempts = draw(adj, starts, rng, n)
        shuffled = np.stack([rng.permutation(ids.ravel()).reshape(2, SIZE) for ids in episodes])
        assert np.all(np.sort(episodes.reshape(n, -1)) == np.sort(shuffled.reshape(n, -1)))
        left, right, perm, refs = split_profiles(features, seed)
        nuisance = cheap[episodes].mean(axis=2)
        distance = np.linalg.norm(nuisance[:, 0] - nuisance[:, 1], axis=-1)
        close = episodes[np.argsort(distance, kind="stable")[:max(1, n // 4)]]
        rows.append(dict(seed=seed, attempts=attempts, distinct_nodes=len(np.unique(episodes)),
                         x=score(features, episodes), cheap=score(cheap, episodes),
                         degree=score(cheap[:, :1], episodes), nnz=score(cheap[:, 1:], episodes),
                         shuffled_x=score(features, shuffled), shuffled_cheap=score(cheap, shuffled),
                         cross=score(left, episodes, right, refs),
                         shuffled_cross=score(left, shuffled, right, refs),
                         permuted_refs=score(left, episodes, right[:, perm], refs),
                         cheap_close=score(cheap, close), cross_close=score(left, close, right, refs)))
    return dict(file=path.name, sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                nodes=adj.shape[0], eligible_starts=len(starts), episodes_per_seed=n, runs=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("npz", nargs="+", type=Path)
    parser.add_argument("--episodes", type=int, default=2000)
    args = parser.parse_args()
    print(json.dumps([run(p, args.episodes) for p in args.npz], indent=2))
