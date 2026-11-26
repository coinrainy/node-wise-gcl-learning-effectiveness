"""Fixed, label-free PPR / mutual feature-kNN relations and Louvain bags."""
import argparse
import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
import networkx as nx
import numpy as np
import torch
import torch.nn.functional as F
from .data import write_json, sha256


@dataclass
class Relations:
    structure: list
    feature: list
    strong: list
    bags: list
    communities: np.ndarray

    @property
    def n(self):
        return len(self.structure)

    def save(self, path):
        write_json(path, dict(structure=self.structure, feature=self.feature,
                             strong=self.strong, bags=self.bags,
                             communities=self.communities.tolist()))

    @classmethod
    def load(cls, path):
        obj = json.loads(Path(path).read_text())
        obj["communities"] = np.asarray(obj["communities"])
        return cls(**obj)


def bags_from_groups(structure, feature, strong, communities):
    bags = []
    for s, f, r in zip(structure, feature, strong):
        s, f, r = set(s), set(f), set(r)
        groups = sorted(set(communities[list(s)]) & set(communities[list(f)]))
        anchor_bags = []
        for g in groups:
            # A group already containing an exact positive gets no second weak event.
            if any(communities[j] == g for j in r):
                continue
            members = sorted(j for j in s | f if communities[j] == g)
            if len(members) >= 2:
                anchor_bags.append(members)
        bags.append(anchor_bags)
    return bags


@torch.no_grad()
def construct(x, edge_index, config):
    n = len(x)
    device = torch.device(config.get("device", "cpu"))
    features = F.normalize(torch.as_tensor(x, device=device, dtype=torch.float32), dim=1)
    similarity = features @ features.T
    similarity.fill_diagonal_(-torch.inf)
    k = min(config["relation_k"], n - 1)
    # Stable ties use ascending node ID, including zero-similarity boundary ties.
    feature_ids = similarity.argsort(dim=1, descending=True, stable=True)[:, :k]
    knn = torch.zeros((n, n), device=device, dtype=torch.bool)
    knn.scatter_(1, feature_ids, similarity.gather(1, feature_ids) > 0)
    mutual = (knn & knn.T).cpu().numpy()
    feature = [np.flatnonzero(row).tolist() for row in mutual]
    del similarity, knn, features
    adjacency = torch.zeros((n, n), device=device, dtype=torch.float32)
    edges = torch.as_tensor(edge_index, device=device)
    adjacency[edges[0], edges[1]] = 1
    adjacency.fill_diagonal_(1)
    transition = adjacency / adjacency.sum(dim=1, keepdim=True)
    eye = torch.eye(n, device=device)
    alpha = config["ppr_alpha"]
    ppr = torch.linalg.solve(eye - (1 - alpha) * transition, alpha * eye)
    residual = float((ppr.sum(dim=1) - 1).abs().max().cpu())
    ppr.fill_diagonal_(-torch.inf)
    structure_ids = ppr.argsort(dim=1, descending=True, stable=True)[:, :k]
    structure_scores = ppr.gather(1, structure_ids).cpu().numpy()
    structure = [ids[scores > 0].tolist() for ids, scores in
                 zip(structure_ids.cpu().numpy(), structure_scores)]
    del adjacency, transition, eye, ppr
    strong = [sorted(set(s) & set(f)) for s, f in zip(structure, feature)]
    graph = nx.Graph()
    graph.add_nodes_from(range(n))
    graph.add_edges_from((int(a), int(b)) for a, b in edge_index.T if a != b)
    groups = nx.community.louvain_communities(graph, resolution=config["louvain_resolution"],
                                            seed=config["community_seed"])
    groups = sorted((sorted(group) for group in groups), key=lambda group: group[0])
    communities = np.empty(n, dtype=np.int64)
    for g, members in enumerate(groups):
        communities[members] = g
    bags = bags_from_groups(structure, feature, strong, communities)
    relation = Relations(structure, feature, strong, bags, communities)
    validate(relation)
    return relation, dict(ppr_row_sum_max_error=residual)


def validate(relation):
    for i, (s, f, r, bags) in enumerate(zip(relation.structure, relation.feature,
                                          relation.strong, relation.bags)):
        s, f, r = set(s), set(f), set(r)
        assert i not in s | f
        assert r == s & f
        seen = set()
        for bag in bags:
            b = set(bag)
            assert len(b) == len(bag) and len(b) >= 2
            assert not (seen & b or r & b)
            assert b <= s | f and b & s and b & f
            assert len(set(relation.communities[list(b)])) == 1
            seen |= b
        assert relation.n - len(s | f) - 1 > 0, "No true node negatives remain"


def random_bags(bags, seed):
    # Per-anchor fixed-union random partition, preserving each ordered bag size.
    result = []
    for i, row in enumerate(bags):
        rng = np.random.default_rng(np.random.SeedSequence([seed, i]))
        members = np.asarray([j for bag in row for j in bag], dtype=np.int64)
        rng.shuffle(members)
        cursor, randomized = 0, []
        for bag in row:
            randomized.append(sorted(members[cursor:cursor + len(bag)].tolist()))
            cursor += len(bag)
        result.append(randomized)
    return result


def statistics(relation):
    sizes = np.array([len(b) for row in relation.bags for b in row])
    counts = np.array([len(row) for row in relation.bags])
    unions = np.array([sum(map(len, row)) for row in relation.bags])
    strong = np.array(list(map(len, relation.strong)))
    uncertain = np.array([len(set(s) | set(f)) for s, f in zip(relation.structure, relation.feature)])
    negatives = relation.n - 1 - uncertain
    def summary(a):
        return dict(mean=float(a.mean()) if len(a) else 0, min=int(a.min()) if len(a) else 0,
                    max=int(a.max()) if len(a) else 0, median=float(np.median(a)) if len(a) else 0)
    return dict(nodes=relation.n, groups=len(set(relation.communities)),
                community_sizes=summary(np.bincount(relation.communities)),
                feature_candidates=summary(np.array(list(map(len, relation.feature)))),
                strong_candidates=summary(strong), strong_coverage=float((strong > 0).mean()),
                weak_coverage=float((counts > 0).mean()),
                multi_bag_coverage=float((counts > 1).mean()), bags_per_anchor=summary(counts),
                bag_sizes=summary(sizes), weak_union=summary(unions),
                actual_node_negatives=summary(negatives),
                multi_bag_given_weak=float((counts > 1).sum() / max(1, (counts > 0).sum())),
                weak_union_total=int(unions.sum()))


def prepare(config, prepared):
    prepared = Path(prepared)
    if (prepared / "relations.json").exists():
        return json.loads((prepared / "relation_statistics.json").read_text())
    with np.load(prepared / "graph.npz") as data:
        relation, extra = construct(data["x"], data["edge_index"], config)
    relation.save(prepared / "relations.json")
    stats = dict(**statistics(relation), **extra, relation_sha256=sha256(prepared / "relations.json"))
    # Label-free control: globally shuffled group assignments preserve global group sizes,
    # but generally change weak-member union, so this is not the matched partition control.
    rng = np.random.default_rng(config["partition_seeds"][0])
    shuffled = relation.communities.copy()
    rng.shuffle(shuffled)
    random_relation = Relations(relation.structure, relation.feature, relation.strong,
        bags_from_groups(relation.structure, relation.feature, relation.strong, shuffled), shuffled)
    stats["global_random_group_diagnostic"] = statistics(random_relation)
    write_json(prepared / "relation_statistics.json", stats)
    return stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--prepared", required=True)
    args = parser.parse_args()
    print(json.dumps(prepare(json.loads(Path(args.config).read_text()), args.prepared), indent=2))

