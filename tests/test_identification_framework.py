from __future__ import annotations

from fractions import Fraction

import numpy as np

from sfs_identifiability.identification import (
    compressed_information,
    equal_prior_bayes_error,
    ordinary_time_mean_piecewise,
    projective_jacobian,
    target_information,
)


def test_projective_jacobian_matches_finite_difference() -> None:
    rng = np.random.default_rng(20260819)
    a = rng.uniform(0.1, 1.5, size=(5, 4))
    h = rng.uniform(0.5, 1.2, size=4)
    b = rng.uniform(0.05, 0.2, size=5)
    v = rng.normal(size=4)
    eps = 1e-7

    def p(x: np.ndarray) -> np.ndarray:
        xi = a @ x + b
        return xi / xi.sum()

    numeric = (p(h + eps * v) - p(h - eps * v)) / (2 * eps)
    analytic = projective_jacobian(a, h, b) @ v
    assert np.max(np.abs(numeric - analytic)) < 3e-9


def test_target_information_detects_unidentified_direction() -> None:
    j = np.array([[1.0, 0.0], [0.0, 0.0]])
    sigma = np.eye(2)
    result = target_information(j, np.array([0.0, 1.0]), sigma)
    assert not result.identified
    assert result.information == 0.0
    assert np.isinf(result.efficient_variance)


def test_zero_first_order_information_does_not_assert_exact_nonidentification() -> None:
    """The tangent diagnostic must not be read as an exact nonlinear theorem."""
    theta = np.linspace(-0.1, 0.1, 101)
    observation = theta**3
    assert np.all(np.diff(observation) > 0)  # globally one-to-one on this grid
    result = target_information(np.array([[0.0]]), np.array([1.0]), np.eye(1))
    assert not result.identified  # zero first-order regular information at theta=0


def test_constant_history_calendar_directional_derivative() -> None:
    edges = np.linspace(0.0, 1.0, 1001)
    centres = 0.5 * (edges[:-1] + edges[1:])
    direction = np.where((centres >= 0.2) & (centres <= 0.4), 1.0, -0.25)
    epsilon = 1e-5
    plus = ordinary_time_mean_piecewise(edges, 1.0 + epsilon * direction, (0.2, 0.4))
    minus = ordinary_time_mean_piecewise(edges, 1.0 - epsilon * direction, (0.2, 0.4))
    numerical = (plus - minus) / (2 * epsilon)
    assert abs(numerical - 1.0) < 2e-3


def test_target_information_matches_closed_form() -> None:
    j = np.array([[2.0, 0.0], [0.0, 1.0]])
    sigma = np.diag([4.0, 1.0])
    # Q = diag(1,1), target a=(1,1), so variance=a'Q^-1a=2.
    result = target_information(j, np.array([1.0, 1.0]), sigma)
    assert result.identified
    assert abs(result.efficient_variance - 2.0) < 1e-12
    assert abs(result.information - 0.5) < 1e-12


def test_information_contracts_under_compression() -> None:
    sigma = np.array([[2.0, 0.3, 0.2], [0.3, 1.0, 0.1], [0.2, 0.1, 1.5]])
    delta = np.array([1.0, -0.4, 0.7])
    full = compressed_information(delta, sigma, np.eye(3))
    lmat = np.array([[1.0, 1.0, 0.0], [0.0, 0.0, 1.0]])
    compressed = compressed_information(delta, sigma, lmat)
    assert compressed <= full + 1e-12


def test_equal_prior_bayes_error_is_monotone() -> None:
    assert equal_prior_bayes_error(0.0) == 0.5
    assert equal_prior_bayes_error(4.0) > equal_prior_bayes_error(9.0)


def test_piecewise_ordinary_mean_constant_history() -> None:
    edges = np.linspace(0.0, 2.0, 9)
    history = np.full(8, 1.75)
    mean = ordinary_time_mean_piecewise(edges, history, (0.3, 1.2), tail_value=1.75)
    assert abs(mean - 1.75) < 1e-12


def test_exact_null_laplace_zeros() -> None:
    residues = (Fraction(4), Fraction(-15), Fraction(12))
    poles = (Fraction(1), Fraction(2), Fraction(3))
    for rate in (Fraction(1), Fraction(3)):
        value = sum((r / (rate + b) for r, b in zip(residues, poles)), Fraction(0))
        assert value == 0


def test_tiny_covariance_eigenvalues_are_retained_relatively() -> None:
    sigma = np.diag([2e-8, 5e-9])
    delta = np.array([1e-4, 2e-5])
    value = compressed_information(delta, sigma, np.eye(2))
    expected = delta[0] ** 2 / sigma[0, 0] + delta[1] ** 2 / sigma[1, 1]
    assert abs(value - expected) < 1e-10
