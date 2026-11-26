import json
from pathlib import Path
import numpy as np
import pytest
import torch
import torch.nn.functional as F
from group_gcl.data import write_json, outer_holdout
from group_gcl.relations import Relations, construct, validate, random_bags
from group_gcl.loss import METHODS, plan, row_loss
from group_gcl.evaluate import validation, final_test


def fixture_relation():
    n = 9
    s, f, r, bags = ([[] for _ in range(n)] for _ in range(4))
    s[0], f[0], r[0] = [1, 2, 4, 5], [1, 3, 6], [1]
    bags[0] = [[2, 3], [4, 5, 6]]
    rel = Relations(s, f, r, bags, np.array([0, 0, 1, 1, 2, 2, 2, 3, 4]))
    validate(rel)
    return rel


def test_identity_is_exact_cross_entropy():
    torch.manual_seed(12)
    logits = torch.randn(9, 9, dtype=torch.float64)
    actual = row_loss(logits, plan(fixture_relation(), "identity"), "identity", .2, 0)
    expected = F.cross_entropy(logits, torch.arange(9), reduction="none")
    torch.testing.assert_close(actual, expected)


def test_explicit_mixed_event_objective():
    logits = torch.randn(9, 9, dtype=torch.float64)
    event = plan(fixture_relation(), "weak_struct")
    p = logits[0].softmax(dim=0)
    expected = -.6 * p[0].log() - .2 * p[1].log() - .1 * p[2:4].sum().log() - .1 * p[4:7].sum().log()
    actual = row_loss(logits, event, "weak_struct", .2, .2)[0]
    torch.testing.assert_close(actual, expected)


def test_set_gradient_and_no_uniform_member_target():
    probabilities = torch.tensor([.4, .2, .095, .005, .03, .03, .04, .1, .1], dtype=torch.float64)
    logits = torch.zeros((9, 9), dtype=torch.float64)
    logits[0] = probabilities.log()
    logits.requires_grad_()
    group = row_loss(logits, plan(fixture_relation(), "weak_struct"), "weak_struct", .2, .2)[0]
    grad = torch.autograd.grad(group, logits, retain_graph=True)[0][0]
    expected = probabilities.clone()
    expected[0] -= .6
    expected[1] -= .2
    expected[2:4] -= .1 * probabilities[2:4] / probabilities[2:4].sum()
    expected[4:7] -= .1 * probabilities[4:7] / probabilities[4:7].sum()
    torch.testing.assert_close(grad, expected)
    assert grad[2:7].abs().max() < 1e-12
    node = row_loss(logits, plan(fixture_relation(), "weak_nodes_group"), "weak_nodes_group", .2, .2)[0]
    node_grad = torch.autograd.grad(node, logits)[0][0]
    assert node_grad[2] > .04 and node_grad[3] < -.04


@pytest.mark.parametrize("method", METHODS)
def test_empty_relations_return_to_identity_and_finite_gradients(method):
    n = 5
    rel = Relations([[] for _ in range(n)], [[] for _ in range(n)],
                    [[] for _ in range(n)], [[] for _ in range(n)], np.arange(n))
    logits = torch.randn(n, n, dtype=torch.float64, requires_grad=True)
    actual = row_loss(logits, plan(rel, method), method, .2, .25)
    expected = F.cross_entropy(logits, torch.arange(n), reduction="none")
    torch.testing.assert_close(actual, expected)
    actual.mean().backward()
    assert torch.isfinite(logits.grad).all()


def test_denominators_and_real_negatives():
    rel = fixture_relation()
    strong = plan(rel, "strong")
    mask = plan(rel, "mask")
    assert torch.where(strong.allowed[0])[0].tolist() == [0, 1, 7, 8]
    assert torch.where(mask.allowed[0])[0].tolist() == [0, 7, 8]
    assert strong.negatives[0] == 2
    reference = plan(rel, "weak_struct")
    for method in ("weak_nodes", "weak_nodes_group", "weak_single", "weak_random", "weak_random_alt"):
        candidate = plan(rel, method)
        assert torch.equal(reference.allowed, candidate.allowed)
        assert torch.equal(reference.negatives, candidate.negatives)
        assert torch.equal(reference.strong_ids, candidate.strong_ids)


def test_random_partition_preserves_exact_union_and_ordered_sizes():
    rel = fixture_relation()
    row = random_bags(rel.bags, 2718)[0]
    assert list(map(len, row)) == [2, 3]
    assert sorted(j for bag in row for j in bag) == [2, 3, 4, 5, 6]
    assert row != rel.bags[0]


def test_one_bag_equals_single_union():
    rel = fixture_relation()
    rel.bags[0] = [[2, 3, 4, 5, 6]]
    # Same weak pool; this test isolates the algebra rather than relation selection.
    logits = torch.randn(9, 9, dtype=torch.float64)
    for method in ("weak_struct", "weak_random"):
        actual = row_loss(logits, plan(rel, method), method, .2, .25)
        expected = row_loss(logits, plan(rel, "weak_single"), "weak_single", .2, .25)
        torch.testing.assert_close(actual, expected)


def test_zero_attribute_similarities_are_not_arbitrary_neighbors():
    n = 7
    x = np.eye(n, dtype=np.float32)
    edge = np.array([[0, 1, 1, 2], [1, 0, 2, 1]], dtype=np.int64)
    rel, stats = construct(x, edge, dict(device="cpu", relation_k=2, ppr_alpha=.15,
                      louvain_resolution=1., community_seed=1729))
    assert all(not row for row in rel.feature)
    assert all(not row for row in rel.strong)
    assert all(not row for row in rel.bags)
    # Isolated node must not gain zero-PPR neighbors from node-ID tie breaking.
    assert rel.structure[6] == []
    assert stats["ppr_row_sum_max_error"] < 1e-5


def test_validation_does_not_require_or_read_test_labels(tmp_path):
    rng = np.random.default_rng(5)
    prepared, run = tmp_path / "prepared", tmp_path / "run"
    prepared.mkdir()
    run.mkdir()
    h = rng.normal(size=(80, 8)).astype(np.float32)
    np.savez_compressed(run / "embeddings.npz", h=h, z=h)
    ids = np.arange(40)
    labels = ids % 2
    np.savez_compressed(prepared / "development_labels.npz", ids=ids, y=labels)
    write_json(prepared / "splits.json", dict(test=list(range(40, 80)),
               splits=[dict(seed=0, train=list(range(20)), validation=list(range(20, 40)))]))
    assert not (prepared / "sealed_test_labels.npz").exists()
    result = validation(run, prepared, dict(c_exponents=[-1, 0]))
    assert 0 <= result["mean_accuracy"] <= 100
    assert len(result["c_grid_results"]) == 2

def test_outer_holdout_has_exact_equal_development_halves():
    labels = np.arange(2708) % 7
    dev, test = outer_holdout(labels, 20261126)
    assert len(dev) == 540 and len(test) == 2168
    assert not set(dev) & set(test)
    assert sorted(np.concatenate([dev, test]).tolist()) == list(range(2708))
    again = outer_holdout(labels, 20261126)
    np.testing.assert_array_equal(dev, again[0])
    np.testing.assert_array_equal(test, again[1])

def test_group_vs_single_is_conditional_group_cross_entropy():
    logits = torch.randn(9, 9, dtype=torch.float64)
    rel = fixture_relation()
    grouped = row_loss(logits, plan(rel, "weak_struct"), "weak_struct", .2, .25)[0]
    single = row_loss(logits, plan(rel, "weak_single"), "weak_single", .2, .25)[0]
    bag_scores = torch.stack([torch.logsumexp(logits[0, bag], dim=0) for bag in rel.bags[0]])
    conditional = -(bag_scores - torch.logsumexp(bag_scores, dim=0)).mean()
    torch.testing.assert_close(grouped - single, .25 * conditional)

def test_final_evaluator_rejects_modified_frozen_artifacts_before_loading_labels(tmp_path):
    run = tmp_path / "run"
    run.mkdir()
    for name in ("embeddings.npz", "probes.pkl", "validation.json"):
        (run / name).write_bytes(b"changed")
    frozen = dict(hashes={name: "incorrect" for name in
                         ("embeddings.npz", "probes.pkl", "validation.json")})
    with pytest.raises(ValueError, match="Frozen artifact changed"):
        final_test(run, tmp_path / "no_test_labels_here", frozen)
