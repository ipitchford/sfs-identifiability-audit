from __future__ import annotations

import numpy as np

from sfs_identifiability.bounds import interval_bounds_with_tv
from sfs_identifiability.null_pairs import analytic_null_pair
from sfs_identifiability.operators import (
    direct_sfs_grid_operator,
    expected_sfs_piecewise,
    moment_grid_operator,
)


def test_constant_history_gives_classical_sfs() -> None:
    n = 30
    edges = np.linspace(0.0, 2.0, 161)
    operator, tail = direct_sfs_grid_operator(n, edges)
    observed = operator @ np.ones(len(edges) - 1) + tail
    expected = 2.0 / np.arange(1, n)
    assert np.max(np.abs(observed - expected)) < 1e-12


def test_expected_sfs_wrapper_matches_operator() -> None:
    n = 12
    edges = np.linspace(0.0, 1.5, 61)
    history = 0.7 + 0.4 * np.sin(np.linspace(0.0, np.pi, 60))
    direct, tail = direct_sfs_grid_operator(n, edges)
    wrapped = expected_sfs_piecewise(n, edges, history)
    assert np.max(np.abs(wrapped - (direct @ history + tail))) < 1e-13


def test_analytic_null_pair_has_machine_checked_properties() -> None:
    result = analytic_null_pair(n=12, precision=100)
    assert result.sign_changes == 11
    assert np.min(result.history_plus) > 0
    assert np.min(result.history_minus) > 0
    assert float(result.max_scaled_moment_residual) < 1e-80


def test_tv_bounds_contain_reference_average() -> None:
    edges = np.linspace(0.0, 2.0, 61)
    reference = np.ones(60)
    result = interval_bounds_with_tv(
        15,
        edges,
        reference,
        (0.8, 1.2),
        tv_budget=2.0,
    )
    assert result.lower <= 1.0 <= result.upper
    assert result.equality_residual_lower < 1e-10
    assert result.equality_residual_upper < 1e-10


def test_moment_operator_constant_history() -> None:
    n = 20
    edges = np.linspace(0.0, 2.0, 81)
    rates, operator, tail = moment_grid_operator(n, edges)
    moments = operator @ np.ones(len(edges) - 1) + tail
    assert np.max(np.abs(moments - 1.0 / rates)) < 1e-14


def test_direct_operator_against_independent_ode_quadrature() -> None:
    from numpy.polynomial.legendre import leggauss
    from scipy.integrate import solve_ivp
    from sfs_identifiability.operators import branch_count_matrix, coalescent_generator

    n = 12
    edges = np.linspace(0.0, 1.5, 61)
    centres = 0.5 * (edges[:-1] + edges[1:])
    history = 0.8 + 0.25 * np.cos(3.0 * centres) ** 2
    direct, tail = direct_sfs_grid_operator(n, edges)
    expected_direct = direct @ history + tail

    q = coalescent_generator(n)
    bmat = branch_count_matrix(n)
    initial = np.zeros(n - 1)
    initial[-1] = 1.0
    solution = solve_ivp(
        lambda _t, state: q @ state,
        (0.0, float(edges[-1])),
        initial,
        method="DOP853",
        rtol=1e-12,
        atol=1e-14,
        dense_output=True,
        max_step=0.02,
    )
    nodes_standard, weights = leggauss(12)
    expected_ode = np.zeros(n - 1)
    for left, right, value in zip(edges[:-1], edges[1:], history):
        nodes = 0.5 * (right - left) * nodes_standard + 0.5 * (right + left)
        expected_ode += value * 0.5 * (right - left) * (
            bmat @ solution.sol(nodes) @ weights
        )
    expected_ode += bmat @ (-np.linalg.inv(q) @ solution.sol(edges[-1]))
    assert np.max(np.abs(expected_ode - expected_direct)) < 1e-11
