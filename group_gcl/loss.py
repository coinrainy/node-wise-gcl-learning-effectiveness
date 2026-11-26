"""One global real-node denominator, singleton or set-valued positive events."""
from dataclasses import dataclass
import numpy as np
import torch
from .relations import random_bags

METHODS = ("identity", "mask", "strong", "weak_nodes", "weak_nodes_group",
           "weak_single", "weak_struct", "weak_random", "weak_random_alt")
WEAK_METHODS = tuple(m for m in METHODS if m.startswith("weak_"))


@dataclass
class EventPlan:
    allowed: torch.Tensor
    strong_ids: torch.Tensor
    strong_mask: torch.Tensor
    bag_ids: torch.Tensor
    bag_member_mask: torch.Tensor
    bag_valid: torch.Tensor
    weak_ids: torch.Tensor
    weak_mask: torch.Tensor
    negatives: torch.Tensor


def _padded(rows):
    width = max(1, max(map(len, rows), default=0))
    ids = np.zeros((len(rows), width), dtype=np.int64)
    mask = np.zeros((len(rows), width), dtype=bool)
    for i, row in enumerate(rows):
        ids[i, :len(row)] = row
        mask[i, :len(row)] = True
    return ids, mask


def plan(relation, method, device="cpu", partition_seeds=(2718, 31415)):
    if method not in METHODS:
        raise ValueError(method)
    n = relation.n
    negative = np.ones((n, n), dtype=bool)
    for i, (s, f) in enumerate(zip(relation.structure, relation.feature)):
        negative[i, list(set(s) | set(f) | {i})] = False
    allowed = negative.copy()
    np.fill_diagonal(allowed, True)
    if method == "identity":
        allowed[:] = True
    strong = relation.strong if method not in ("identity", "mask") else [[] for _ in range(n)]
    bags = relation.bags if method in WEAK_METHODS else [[] for _ in range(n)]
    if method.startswith("weak_random"):
        bags = random_bags(bags, partition_seeds[method.endswith("_alt")])
    for i, (r, row) in enumerate(zip(strong, bags)):
        allowed[i, r] = True
        for bag in row:
            allowed[i, bag] = True
    strong_ids, strong_mask = _padded(strong)
    weak_ids, weak_mask = _padded([[j for bag in row for j in bag] for row in bags])
    b_max = max(1, max(map(len, bags)))
    m_max = max(1, max((len(b) for row in bags for b in row), default=0))
    bag_ids = np.zeros((n, b_max, m_max), dtype=np.int64)
    bag_member_mask = np.zeros_like(bag_ids, dtype=bool)
    bag_valid = np.zeros((n, b_max), dtype=bool)
    for i, row in enumerate(bags):
        for g, bag in enumerate(row):
            bag_ids[i, g, :len(bag)] = bag
            bag_member_mask[i, g, :len(bag)] = True
            bag_valid[i, g] = True
        # A finite dummy prevents logsumexp(all -inf) backward NaNs for empty events.
        for g in range(len(row), b_max):
            bag_ids[i, g, 0] = i
            bag_member_mask[i, g, 0] = True
    tensors = (allowed, strong_ids, strong_mask, bag_ids, bag_member_mask,
               bag_valid, weak_ids, weak_mask, negative.sum(axis=1))
    return EventPlan(*(torch.as_tensor(value, device=device) for value in tensors))


def row_loss(logits, event, method, strong_weight, weak_weight):
    n = len(logits)
    anchors = torch.arange(n, device=logits.device)
    log_denom = torch.logsumexp(logits.masked_fill(~event.allowed, -torch.inf), dim=1)
    r_count = event.strong_mask.sum(dim=1)
    b_count = event.bag_valid.sum(dim=1)
    mass_r = strong_weight * (r_count > 0).to(logits.dtype)
    mass_b = weak_weight * (b_count > 0).to(logits.dtype) if method in WEAK_METHODS else torch.zeros_like(mass_r)
    mass_id = 1 - mass_r - mass_b
    r_scores = logits[anchors[:, None], event.strong_ids]
    strong_term = (r_scores * event.strong_mask).sum(1) / r_count.clamp_min(1)
    numerator = mass_id * logits.diag() + mass_r * strong_term
    if method in WEAK_METHODS:
        if method == "weak_single":
            scores = logits[anchors[:, None], event.weak_ids]
            # The same finite dummy convention for anchors without any weak union.
            keep = event.weak_mask.clone()
            keep[~keep.any(dim=1), 0] = True
            weak_term = torch.logsumexp(scores.masked_fill(~keep, -torch.inf), dim=1)
        elif method == "weak_nodes":
            scores = logits[anchors[:, None], event.weak_ids]
            weak_term = (scores * event.weak_mask).sum(1) / event.weak_mask.sum(1).clamp_min(1)
        else:
            scores = logits[anchors[:, None, None], event.bag_ids]
            if method == "weak_nodes_group":
                values = (scores * event.bag_member_mask).sum(2) / event.bag_member_mask.sum(2)
            else:
                values = torch.logsumexp(scores.masked_fill(~event.bag_member_mask, -torch.inf), dim=2)
            weak_term = (values * event.bag_valid).sum(1) / b_count.clamp_min(1)
        numerator = numerator + mass_b * weak_term
    # Event masses sum to one, so the denominator appears exactly once.
    return log_denom - numerator

