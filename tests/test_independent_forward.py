from __future__ import annotations

import numpy as np
import pytest

from sfs_identifiability.independent_forward import (
    IndependentForward,
    exact_invertibility_certificate,
    sfs_weight_matrix_exact,
    tavare_coefficients,
    verify_block_counts_by_enumeration,
)
from sfs_identifiability.operators import direct_sfs_grid_operator


def test_tavare_exact_identities_gate_construction() -> None:
    for n in (2, 3, 8, 15):
        tavare_coefficients(n)


def test_block_count_formula_matches_exact_enumeration() -> None:
    for n in (2, 3, 5, 8):
        verify_block_counts_by_enumeration(n)


def test_constant_history_identity_is_exact_rational() -> None:
    sfs_weight_matrix_exact(20)


def test_weight_matrix_exactly_invertible() -> None:
    for n in (12, 15, 30):
        invertible, determinant, condition = exact_invertibility_certificate(n)
        assert invertible
        assert determinant != "0"
        assert np.isfinite(condition)


def test_independent_route_matches_primary_on_nonconstant_histories() -> None:
    n = 12
    edges = np.linspace(0.0, 1.5, 61)
    centres = 0.5 * (edges[:-1] + edges[1:])
    forward = IndependentForward.build(n)
    operator, tail = direct_sfs_grid_operator(n, edges)
    histories = [
        np.where((centres > 0.5) & (centres < 0.8), 0.15, 1.1),
        0.8 + 0.25 * np.cos(3.0 * centres) ** 2,
        0.5 + centres / 2.0,
    ]
    for history in histories:
        primary = operator @ history + tail
        independent = forward.expected_sfs_piecewise_constant(edges, history)
        assert np.max(np.abs(primary - independent)) < 1e-12


def test_independent_route_matches_primary_at_n30_bottleneck() -> None:
    n = 30
    edges = np.linspace(0.0, 2.0, 161)
    centres = 0.5 * (edges[:-1] + edges[1:])
    severe = np.ones(len(centres))
    severe[(centres >= 0.7) & (centres < 0.9)] = 0.1
    forward = IndependentForward.build(n)
    operator, tail = direct_sfs_grid_operator(n, edges)
    primary = operator @ severe + tail
    independent = forward.expected_sfs_piecewise_constant(edges, severe)
    assert np.max(np.abs(primary - independent)) < 1e-12


def test_piecewise_linear_reduces_to_constant() -> None:
    n = 12
    nodes = np.linspace(0.0, 2.0, 41)
    forward = IndependentForward.build(n)
    constant = forward.expected_sfs_piecewise_linear(nodes, np.ones(41))
    classical = 2.0 / np.arange(1, n)
    assert np.max(np.abs(constant - classical)) < 1e-12


def test_grid_origin_is_enforced() -> None:
    forward = IndependentForward.build(6)
    with pytest.raises(ValueError):
        forward.expected_sfs_piecewise_constant([0.5, 1.0], [1.0])
    with pytest.raises(ValueError):
        forward.expected_sfs_piecewise_linear([0.5, 1.0], [1.0, 1.0])
