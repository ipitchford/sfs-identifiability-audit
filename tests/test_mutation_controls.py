"""Mutation and negative controls: each deliberate corruption must be caught.

A green replay only demonstrates live acceptance logic if deliberately wrong
inputs turn it red. Every control here corrupts one load-bearing component of
the primary implementation and asserts that the second-route cross-checks
detect the corruption by a wide margin. The thresholds are far above the
10^-12 agreement of the uncorrupted pipeline, so these tests cannot pass by
accident.
"""

from __future__ import annotations

import mpmath as mp
import numpy as np
import pytest
from scipy.linalg import expm

from sfs_identifiability.bounds import interval_bounds_with_tv
from sfs_identifiability.independent_forward import IndependentForward
from sfs_identifiability.null_pairs import analytic_null_pair
from sfs_identifiability.operators import (
    branch_count_matrix,
    coalescent_generator,
    direct_sfs_grid_operator,
)

N = 12
EDGES = np.linspace(0.0, 1.5, 61)
CENTRES = 0.5 * (EDGES[:-1] + EDGES[1:])
HISTORY = np.where((CENTRES > 0.5) & (CENTRES < 0.8), 0.15, 1.1)
DETECTION_THRESHOLD = 1e-4
CLEAN_THRESHOLD = 1e-12


def _sfs_from_primitives(
    q: np.ndarray,
    bmat: np.ndarray,
    *,
    include_tail: bool = True,
    roll: int = 0,
) -> np.ndarray:
    """Rebuild the primary pipeline from (possibly corrupted) primitives."""
    q_inv = np.linalg.inv(q)
    initial = np.zeros(N - 1)
    initial[-1] = 1.0
    columns = []
    for left, right in zip(EDGES[:-1], EDGES[1:]):
        integrated = q_inv @ (expm(q * right) - expm(q * left)) @ initial
        columns.append(bmat @ integrated)
    operator = np.column_stack(columns)
    sfs = operator @ HISTORY
    if include_tail:
        sfs = sfs + bmat @ (-q_inv @ expm(q * EDGES[-1]) @ initial)
    if roll:
        sfs = np.roll(sfs, roll)
    return sfs


@pytest.fixture(scope="module")
def independent_reference() -> np.ndarray:
    forward = IndependentForward.build(N)
    return forward.expected_sfs_piecewise_constant(EDGES, HISTORY)


def test_clean_pipeline_agrees(independent_reference: np.ndarray) -> None:
    operator, tail = direct_sfs_grid_operator(N, EDGES)
    clean = operator @ HISTORY + tail
    assert np.max(np.abs(clean - independent_reference)) < CLEAN_THRESHOLD


def test_control_transposed_generator_detected(
    independent_reference: np.ndarray,
) -> None:
    corrupted = _sfs_from_primitives(
        coalescent_generator(N).T, branch_count_matrix(N)
    )
    assert np.max(np.abs(corrupted - independent_reference)) > DETECTION_THRESHOLD


def test_control_altered_coalescence_rate_detected(
    independent_reference: np.ndarray,
) -> None:
    q = coalescent_generator(N)
    q[3, 3] *= 1.01  # one wrong diagonal rate
    corrupted = _sfs_from_primitives(q, branch_count_matrix(N))
    assert np.max(np.abs(corrupted - independent_reference)) > DETECTION_THRESHOLD


def test_control_perturbed_branch_counts_detected(
    independent_reference: np.ndarray,
) -> None:
    bmat = branch_count_matrix(N)
    bmat[2, 4] += 0.01
    corrupted = _sfs_from_primitives(coalescent_generator(N), bmat)
    assert np.max(np.abs(corrupted - independent_reference)) > DETECTION_THRESHOLD


def test_control_frequency_index_offset_detected(
    independent_reference: np.ndarray,
) -> None:
    corrupted = _sfs_from_primitives(
        coalescent_generator(N), branch_count_matrix(N), roll=1
    )
    assert np.max(np.abs(corrupted - independent_reference)) > DETECTION_THRESHOLD


def test_control_omitted_tail_detected(independent_reference: np.ndarray) -> None:
    corrupted = _sfs_from_primitives(
        coalescent_generator(N), branch_count_matrix(N), include_tail=False
    )
    assert np.max(np.abs(corrupted - independent_reference)) > DETECTION_THRESHOLD


def test_control_corrupted_bound_history_detected() -> None:
    edges = np.linspace(0.0, 2.0, 61)
    result = interval_bounds_with_tv(
        15, edges, np.ones(60), (0.8, 1.2), tv_budget=2.0
    )
    assert result.equality_residual_upper < 1e-8
    from sfs_identifiability.operators import moment_grid_operator

    _, operator, _ = moment_grid_operator(15, edges)
    target = operator @ np.ones(60)
    corrupted = result.upper_history.copy()
    corrupted[5] += 0.5
    residual = float(np.max(np.abs(operator @ corrupted - target)))
    assert residual > 1e-3


def test_negative_control_zero_budget_collapses_interval() -> None:
    edges = np.linspace(0.0, 2.0, 61)
    result = interval_bounds_with_tv(
        15, edges, np.ones(60), (0.8, 1.2), tv_budget=0.0
    )
    assert abs(result.lower - 1.0) < 1e-7
    assert abs(result.upper - 1.0) < 1e-7


def test_control_corrupted_null_residue_detected() -> None:
    result = analytic_null_pair(n=10, precision=80)
    assert float(result.max_scaled_moment_residual) < 1e-60
    with mp.workdps(80):
        residues = [mp.mpf(value) for value in result.residues]
        residues[3] *= mp.mpf("1.001")
        rates = [mp.mpf(m * (m - 1)) / 2 for m in range(2, 11)]
        poles = [mp.mpf(j) for j in range(1, 11)]
        corrupted = max(
            abs(sum(r / (rate + pole) for r, pole in zip(residues, poles)))
            for rate in rates
        )
    assert float(corrupted) > 1e-8
