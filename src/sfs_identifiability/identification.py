"""Target-specific identification, information and calendar-time utilities.

The module separates three objects:

* structural identification: whether a target is constant on observation fibres;
* coordinate validity: whether the target has been expressed in the physical
  time coordinate claimed by the interpretation;
* stable information: how covariance weights observable target-changing
  directions after the observation map and any compression.

The functions are small numerical counterparts of the theorems in
``manuscript/what_finite_expected_spectrum_can_identify.md`` and the claims in
``CLAIMS.json``. They do not fit demographic models.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

import numpy as np
from scipy.stats import norm

Array = np.ndarray


def normalise(x: Iterable[float]) -> Array:
    """Return a non-negative finite vector as a composition."""
    arr = np.asarray(list(x), dtype=float)
    total = float(arr.sum())
    if arr.ndim != 1 or np.any(arr < 0) or not np.isfinite(total) or total <= 0:
        raise ValueError("x must be finite, non-negative and have positive total")
    return arr / total


def projective_jacobian(operator: Array, state: Array, offset: Array) -> Array:
    """Jacobian of h -> (A h + b) / 1'(A h + b)."""
    a = np.asarray(operator, dtype=float)
    h = np.asarray(state, dtype=float)
    b = np.asarray(offset, dtype=float)
    if a.ndim != 2 or h.shape != (a.shape[1],) or b.shape != (a.shape[0],):
        raise ValueError("dimension mismatch")
    xi = a @ h + b
    total = float(xi.sum())
    if np.any(xi < 0) or total <= 0:
        raise ValueError("expected summary must be non-negative with positive total")
    p = xi / total
    return (a - np.outer(p, a.sum(axis=0))) / total


def psd_pseudoinverse(matrix: Array, *, rtol: float = 1e-11) -> tuple[Array, int]:
    """Symmetric PSD pseudoinverse and numerical rank."""
    sigma = np.asarray(matrix, dtype=float)
    if sigma.ndim != 2 or sigma.shape[0] != sigma.shape[1]:
        raise ValueError("matrix must be square")
    sigma = (sigma + sigma.T) / 2.0
    values, vectors = np.linalg.eigh(sigma)
    scale = max(float(np.max(np.abs(values), initial=0.0)), np.finfo(float).tiny)
    if float(np.min(values, initial=0.0)) < -rtol * scale:
        raise ValueError("matrix is not positive semidefinite within tolerance")
    keep = values > rtol * scale
    if not np.any(keep):
        return np.zeros_like(sigma), 0
    inverse = (vectors[:, keep] / values[keep]) @ vectors[:, keep].T
    return (inverse + inverse.T) / 2.0, int(keep.sum())


def directional_information(delta: Array, covariance: Array, *, rtol: float = 1e-11) -> float:
    """Return d^2 = delta' Sigma^+ delta.

    If the mean contrast has a component in the covariance null space, the two
    degenerate Gaussian laws are mutually singular and the separation is
    infinite rather than zero.
    """
    d = np.asarray(delta, dtype=float)
    sigma = np.asarray(covariance, dtype=float)
    pinv, _ = psd_pseudoinverse(sigma, rtol=rtol)
    projector = sigma @ pinv
    unsupported = d - projector @ d
    if np.linalg.norm(unsupported) > rtol * max(1.0, np.linalg.norm(d)):
        return float("inf")
    value = float(d @ pinv @ d)
    return max(value, 0.0)


def compressed_information(delta: Array, covariance: Array, compression: Array) -> float:
    """Directional information after the known linear map L."""
    lmat = np.asarray(compression, dtype=float)
    d = np.asarray(delta, dtype=float)
    sigma = np.asarray(covariance, dtype=float)
    return directional_information(lmat @ d, lmat @ sigma @ lmat.T)


def equal_prior_bayes_error(d_squared: float) -> float:
    """Optimal equal-prior classification error for two common-covariance Gaussians."""
    if d_squared < 0:
        raise ValueError("d_squared must be non-negative")
    return float(norm.cdf(-np.sqrt(d_squared) / 2.0))


def one_sided_power(d_squared: float, alpha: float) -> float:
    """Power of the optimal standardized score for H0:mu0 versus H1:mu1."""
    if d_squared < 0 or not 0 < alpha < 1:
        raise ValueError("invalid d_squared or alpha")
    return float(norm.cdf(np.sqrt(d_squared) - norm.ppf(1.0 - alpha)))


@dataclass(frozen=True)
class TargetInformation:
    """First-order target information for a Gaussian mean experiment."""

    identified: bool
    information: float
    efficient_variance: float
    information_matrix_rank: int
    target_row_residual: float


def target_information(jacobian: Array, target_gradient: Array, covariance: Array, *, rtol: float = 1e-10) -> TargetInformation:
    """Compute target-specific local information.

    For J = D F, a = D T and Q = J' Sigma^+ J, the target is first-order
    regularly identified in the tangent experiment precisely when a lies in
    range(Q)=range(J') on the declared tangent coordinates. If so,

        I_T = 1 / (a' Q^+ a),

    and the reciprocal is the local Gaussian efficient-variance bound.
    Otherwise I_T=0 and the regular variance bound is infinite. This diagnostic
    is not an exact nonlinear identification theorem; F(theta)=theta**3 at zero
    is the standard higher-order counterexample.
    """
    j = np.asarray(jacobian, dtype=float)
    a = np.asarray(target_gradient, dtype=float)
    sigma = np.asarray(covariance, dtype=float)
    if j.ndim != 2 or a.shape != (j.shape[1],) or sigma.shape != (j.shape[0], j.shape[0]):
        raise ValueError("dimension mismatch")
    sigma_pinv, _ = psd_pseudoinverse(sigma, rtol=rtol)
    support_residual = j - (sigma @ sigma_pinv) @ j
    if np.linalg.norm(support_residual) > rtol * max(1.0, np.linalg.norm(j)):
        raise ValueError("jacobian contains mean shifts outside covariance support")
    q = (j.T @ sigma_pinv @ j)
    q = (q + q.T) / 2.0
    q_pinv, rank = psd_pseudoinverse(q, rtol=rtol)
    projection = q @ q_pinv @ a
    residual = float(np.linalg.norm(a - projection))
    tolerance = rtol * max(1.0, float(np.linalg.norm(a)))
    if residual > tolerance:
        return TargetInformation(False, 0.0, float("inf"), rank, residual)
    variance = float(a @ q_pinv @ a)
    if variance <= 0:
        # a=0 is a locally constant target. It needs no information.
        return TargetInformation(True, float("inf"), 0.0, rank, residual)
    return TargetInformation(True, 1.0 / variance, variance, rank, residual)


def cumulative_ordinary_time(tau_edges: Array, history: Array) -> Array:
    """u_h(tau) on grid edges for piecewise-constant h."""
    edges = np.asarray(tau_edges, dtype=float)
    h = np.asarray(history, dtype=float)
    if edges.shape != (h.size + 1,) or not np.all(np.diff(edges) > 0) or np.any(h <= 0):
        raise ValueError("invalid grid or history")
    return np.r_[0.0, np.cumsum(np.diff(edges) * h)]


def ordinary_time_mean_piecewise(
    tau_edges: Array,
    history: Array,
    ordinary_window: tuple[float, float],
    *,
    tail_value: float = 1.0,
) -> float:
    """Exact mean relative size over an ordinary-time window.

    The grid is in transformed time. The ordinary-time width of cell j is
    h_j * Delta tau, and the integral of size over that cell is h_j times
    that ordinary-time overlap.
    """
    a, b = map(float, ordinary_window)
    if not 0 <= a < b or tail_value <= 0:
        raise ValueError("invalid window or tail")
    edges = np.asarray(tau_edges, dtype=float)
    h = np.asarray(history, dtype=float)
    ages = cumulative_ordinary_time(edges, h)
    integral = 0.0
    for index, value in enumerate(h):
        overlap = max(0.0, min(ages[index + 1], b) - max(ages[index], a))
        integral += float(value) * overlap
    if b > ages[-1]:
        overlap = max(0.0, b - max(a, ages[-1]))
        integral += float(tail_value) * overlap
    return integral / (b - a)


def ordinary_time_ratio_piecewise(
    tau_edges: Array,
    history: Array,
    claim_window: tuple[float, float],
    reference_window: tuple[float, float],
    *,
    tail_value: float = 1.0,
) -> float:
    reference = ordinary_time_mean_piecewise(
        tau_edges, history, reference_window, tail_value=tail_value
    )
    if reference <= 0:
        raise ValueError("reference mean must be positive")
    return ordinary_time_mean_piecewise(
        tau_edges, history, claim_window, tail_value=tail_value
    ) / reference
