"""Exact and numerical regression tests for folded-SFS identification."""

from fractions import Fraction
from math import comb

import numpy as np
import pytest

from sfs_identifiability.folded import (
    even_lineages,
    fold_sfs,
    folded_even_weight_matrix_exact,
    folded_kernel_rates,
    folded_null_laplace,
    folded_null_residues,
    folded_rank_certificate,
    folded_sfs_grid_operator,
    folded_weight_matrix_exact,
    folding_matrix,
)
from sfs_identifiability.independent_forward import sfs_weight_matrix_exact
from sfs_identifiability.operators import direct_sfs_grid_operator


@pytest.mark.parametrize("n", range(2, 21))
def test_folding_preserves_total_and_has_expected_rank(n: int) -> None:
    unfolded = np.arange(1, n, dtype=float)
    folded = fold_sfs(unfolded)
    assert folded.shape == (n // 2,)
    assert np.sum(folded) == np.sum(unfolded)
    assert np.linalg.matrix_rank(folding_matrix(n)) == n // 2


@pytest.mark.parametrize("n", range(2, 21))
def test_exact_weight_parity_identity(n: int) -> None:
    weights = sfs_weight_matrix_exact(n)
    for b in range(1, n):
        for m in range(2, n + 1):
            assert weights[n - b - 1][m - 2] == (-1) ** m * weights[b - 1][m - 2]


@pytest.mark.parametrize("n", range(2, 31))
def test_folding_annihilates_exactly_the_odd_moment_columns(n: int) -> None:
    folded = folded_weight_matrix_exact(n)
    for m in range(3, n + 1, 2):
        assert all(row[m - 2] == 0 for row in folded)

    certificate = folded_rank_certificate(n)
    assert certificate.odd_columns_zero
    assert certificate.even_block_determinant != 0
    assert certificate.full_row_rank
    assert len(certificate.even_lineages) == n // 2
    assert len(folded_even_weight_matrix_exact(n)) == n // 2


@pytest.mark.parametrize("r", range(1, 15))
def test_odd_sample_increment_adds_no_folded_kernel(r: int) -> None:
    assert folded_kernel_rates(2 * r) == folded_kernel_rates(2 * r + 1)
    assert even_lineages(2 * r) == even_lineages(2 * r + 1)


def test_grid_operator_folding_commutes() -> None:
    n = 9
    edges = np.array([0.0, 0.02, 0.08, 0.25, 0.7, 1.4])
    unfolded_operator, unfolded_tail = direct_sfs_grid_operator(n, edges)
    folded_operator, folded_tail = folded_sfs_grid_operator(n, edges)
    z = folding_matrix(n)
    np.testing.assert_allclose(folded_operator, z @ unfolded_operator, rtol=0, atol=0)
    np.testing.assert_allclose(folded_tail, z @ unfolded_tail, rtol=0, atol=0)


def test_n5_folded_only_null_pair_exactly() -> None:
    n = 5
    rates, poles, residues = folded_null_residues(n, (1, 2, 3))
    assert rates == (Fraction(1), Fraction(6))
    assert residues == (Fraction(7), Fraction(-24), Fraction(18))

    moment_change = [
        folded_null_laplace(comb(m, 2), rates, poles) for m in range(2, n + 1)
    ]
    assert moment_change == [
        Fraction(0),
        Fraction(-1, 20),
        Fraction(0),
        Fraction(3, 143),
    ]

    weights = sfs_weight_matrix_exact(n)
    unfolded_change = [
        sum((weight * change for weight, change in zip(row, moment_change)), Fraction(0))
        for row in weights
    ]
    assert unfolded_change == [
        Fraction(-57, 572),
        Fraction(-29, 572),
        Fraction(29, 572),
        Fraction(57, 572),
    ]
    assert list(fold_sfs(np.asarray(unfolded_change, dtype=object))) == [
        Fraction(0),
        Fraction(0),
    ]
    assert any(value != 0 for value in unfolded_change)
