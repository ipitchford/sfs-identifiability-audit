"""Exact operators and certificates for the folded site-frequency spectrum.

For a sample of ``n`` haplotypes, the unfolded expected branch-length spectrum
has entries ``gamma_b`` for derived count ``b=1,...,n-1``.  The folded spectrum
has ``floor(n/2)`` entries

    f_d = gamma_d + gamma_{n-d},  d < n/2,
    f_{n/2} = gamma_{n/2},        n even.

If ``gamma = W c`` with ``c_m = integral h(tau) exp[-C(m,2) tau] dtau``, the
folded operator ``Y = Z W`` annihilates every odd-lineage column and its square
even-lineage block is nonsingular.  Consequently, the exact folded spectrum is
linearly equivalent to ``(c_2, c_4, ..., c_{2 floor(n/2)})``.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import comb, exp
from typing import Iterable, Sequence

import numpy as np


def folded_bin_count(n: int) -> int:
    """Return the number of bins in a folded SFS for ``n`` haplotypes."""
    if n < 2:
        raise ValueError("n must be at least 2")
    return n // 2


def folding_matrix(n: int, *, dtype: object = float) -> np.ndarray:
    """Return the total-preserving folded-SFS matrix ``Z_n``.

    Rows are minor-allele counts ``d=1,...,floor(n/2)`` and columns are
    unfolded derived counts ``b=1,...,n-1``.  The middle bin for even ``n`` is
    retained once, not doubled.
    """
    r = folded_bin_count(n)
    out = np.zeros((r, n - 1), dtype=dtype)
    one = Fraction(1) if dtype is object else 1
    for d in range(1, r + 1):
        out[d - 1, d - 1] = one
        complement = n - d
        if complement != d:
            out[d - 1, complement - 1] = one
    return out


def fold_sfs(sfs: Iterable[float]) -> np.ndarray:
    """Fold an unfolded SFS while preserving its total.

    The sample size is inferred as ``len(sfs) + 1``.  Numeric and exact-object
    arrays are both supported.
    """
    arr = np.asarray(list(sfs))
    if arr.ndim != 1 or arr.size < 1:
        raise ValueError("sfs must be a one-dimensional non-empty sequence")
    n = int(arr.size + 1)
    if np.issubdtype(arr.dtype, np.number) and not np.all(np.isfinite(arr)):
        raise ValueError("sfs entries must be finite")
    return folding_matrix(n, dtype=object if arr.dtype == object else arr.dtype) @ arr


def even_lineages(n: int) -> tuple[int, ...]:
    """Return the lineage counts retained by exact folding: 2, 4, ..., 2 floor(n/2)."""
    r = folded_bin_count(n)
    return tuple(2 * j for j in range(1, r + 1))


def folded_kernel_rates(n: int) -> tuple[int, ...]:
    """Return the coalescent rates C(m,2) for the retained even lineages."""
    return tuple(comb(m, 2) for m in even_lineages(n))


def folded_sfs_grid_operator(
    n: int, edges: Iterable[float]
) -> tuple[np.ndarray, np.ndarray]:
    """Map a piecewise-constant transformed history directly to the folded SFS."""
    from .operators import direct_sfs_grid_operator

    operator, tail = direct_sfs_grid_operator(n, edges)
    z = folding_matrix(n)
    return z @ operator, z @ tail


def folded_piecewise_linear_sfs_operator(
    n: int, nodes: Iterable[float]
) -> tuple[np.ndarray, np.ndarray]:
    """Map continuous piecewise-linear history node values to the folded SFS."""
    from .operators import piecewise_linear_sfs_operator

    operator, tail = piecewise_linear_sfs_operator(n, nodes)
    z = folding_matrix(n)
    return z @ operator, z @ tail


def folded_weight_matrix_exact(n: int) -> list[list[Fraction]]:
    """Return exact ``Y = ZW`` mapping all coalescence moments to folded bins."""
    from .independent_forward import sfs_weight_matrix_exact

    weights = sfs_weight_matrix_exact(n)
    r = folded_bin_count(n)
    folded: list[list[Fraction]] = []
    for d in range(1, r + 1):
        row = list(weights[d - 1])
        complement = n - d
        if complement != d:
            row = [
                left + right
                for left, right in zip(row, weights[complement - 1])
            ]
        folded.append(row)
    return folded


def folded_even_weight_matrix_exact(n: int) -> list[list[Fraction]]:
    """Return the square block mapping even moments to folded bins."""
    folded = folded_weight_matrix_exact(n)
    columns = [m - 2 for m in even_lineages(n)]
    return [[row[column] for column in columns] for row in folded]


def _fraction_determinant(matrix: Sequence[Sequence[Fraction]]) -> Fraction:
    """Compute a square determinant by exact Gaussian elimination."""
    size = len(matrix)
    if any(len(row) != size for row in matrix):
        raise ValueError("matrix must be square")
    work = [[Fraction(value) for value in row] for row in matrix]
    determinant = Fraction(1)
    sign = 1
    for column in range(size):
        pivot_row = next(
            (row for row in range(column, size) if work[row][column] != 0),
            None,
        )
        if pivot_row is None:
            return Fraction(0)
        if pivot_row != column:
            work[column], work[pivot_row] = work[pivot_row], work[column]
            sign = -sign
        pivot = work[column][column]
        determinant *= pivot
        for row in range(column + 1, size):
            if work[row][column] == 0:
                continue
            factor = work[row][column] / pivot
            for col in range(column, size):
                work[row][col] -= factor * work[column][col]
    return determinant * sign


@dataclass(frozen=True)
class FoldedRankCertificate:
    """Exact finite-dimensional certificate for the folded moment equivalence."""

    sample_size: int
    folded_bins: int
    even_lineages: tuple[int, ...]
    odd_columns_zero: bool
    even_block_determinant: Fraction

    @property
    def full_row_rank(self) -> bool:
        return self.odd_columns_zero and self.even_block_determinant != 0


def folded_rank_certificate(n: int) -> FoldedRankCertificate:
    """Certify exactly that folding retains all and only the even moments."""
    folded = folded_weight_matrix_exact(n)
    odd_columns = [m - 2 for m in range(3, n + 1, 2)]
    odd_zero = all(row[column] == 0 for row in folded for column in odd_columns)
    determinant = _fraction_determinant(folded_even_weight_matrix_exact(n))
    return FoldedRankCertificate(
        sample_size=n,
        folded_bins=folded_bin_count(n),
        even_lineages=even_lineages(n),
        odd_columns_zero=odd_zero,
        even_block_determinant=determinant,
    )


def folded_null_residues(
    n: int, poles: Sequence[int | Fraction]
) -> tuple[tuple[Fraction, ...], tuple[Fraction, ...], tuple[Fraction, ...]]:
    """Construct an exact finite-exponential null direction for a folded SFS.

    Let ``lambda_j = C(2j,2)`` and let ``beta_l`` be ``r+1`` distinct positive
    poles, where ``r=floor(n/2)``.  The rational function

        G(s) = product_j (s-lambda_j) / product_l (s+beta_l)

    has partial fractions ``sum_l residue_l/(s+beta_l)``.  Therefore
    ``g(tau)=sum_l residue_l exp(-beta_l tau)`` has Laplace transform zero at
    every retained even-lineage rate, while it is nonzero at every omitted odd
    lineage rate.
    """
    rates = tuple(Fraction(rate) for rate in folded_kernel_rates(n))
    beta = tuple(Fraction(value) for value in poles)
    if len(beta) != len(rates) + 1:
        raise ValueError("poles must contain floor(n/2)+1 values")
    if any(value <= 0 for value in beta):
        raise ValueError("poles must be positive")
    if len(set(beta)) != len(beta):
        raise ValueError("poles must be distinct")

    residues: list[Fraction] = []
    for index, pole in enumerate(beta):
        numerator = Fraction(1)
        for rate in rates:
            numerator *= -pole - rate
        denominator = Fraction(1)
        for other_index, other in enumerate(beta):
            if other_index != index:
                denominator *= other - pole
        residues.append(numerator / denominator)
    return rates, beta, tuple(residues)


def folded_null_laplace(
    s: int | Fraction,
    rates: Sequence[int | Fraction],
    poles: Sequence[int | Fraction],
) -> Fraction:
    """Evaluate the exact rational Laplace transform used by the null family."""
    value = Fraction(s)
    numerator = Fraction(1)
    denominator = Fraction(1)
    for rate in rates:
        numerator *= value - Fraction(rate)
    for pole in poles:
        denominator *= value + Fraction(pole)
    return numerator / denominator


def folded_null_value(
    tau: float,
    poles: Sequence[int | Fraction],
    residues: Sequence[int | Fraction],
) -> float:
    """Evaluate the finite-exponential folded null direction ``g(tau)``."""
    if tau < 0 or not np.isfinite(tau):
        raise ValueError("tau must be finite and non-negative")
    if len(poles) != len(residues):
        raise ValueError("poles and residues must have equal length")
    return float(
        sum(float(Fraction(r)) * exp(-float(Fraction(p)) * tau) for p, r in zip(poles, residues))
    )
