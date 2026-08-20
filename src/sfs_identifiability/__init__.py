"""Tools for auditing SFS-based demographic identifiability."""

from .operators import (
    branch_count_matrix,
    coalescent_generator,
    direct_sfs_grid_operator,
    expected_sfs_piecewise,
    moment_grid_operator,
    normalise_sfs,
    piecewise_linear_sfs_operator,
)
from .null_pairs import analytic_null_pair
from .resolution import interval_projection_kernel
from .bounds import interval_bounds_with_tv
from .independent_forward import (
    IndependentForward,
    exact_invertibility_certificate,
)
from .folded import (
    FoldedRankCertificate,
    even_lineages,
    fold_sfs,
    folded_bin_count,
    folded_even_weight_matrix_exact,
    folded_kernel_rates,
    folded_null_laplace,
    folded_null_residues,
    folded_null_value,
    folded_piecewise_linear_sfs_operator,
    folded_rank_certificate,
    folded_sfs_grid_operator,
    folded_weight_matrix_exact,
    folding_matrix,
)

__all__ = [
    "branch_count_matrix",
    "coalescent_generator",
    "direct_sfs_grid_operator",
    "expected_sfs_piecewise",
    "moment_grid_operator",
    "normalise_sfs",
    "piecewise_linear_sfs_operator",
    "analytic_null_pair",
    "interval_projection_kernel",
    "interval_bounds_with_tv",
    "IndependentForward",
    "exact_invertibility_certificate",
    "FoldedRankCertificate",
    "even_lineages",
    "fold_sfs",
    "folded_bin_count",
    "folded_even_weight_matrix_exact",
    "folded_kernel_rates",
    "folded_null_laplace",
    "folded_null_residues",
    "folded_null_value",
    "folded_piecewise_linear_sfs_operator",
    "folded_rank_certificate",
    "folded_sfs_grid_operator",
    "folded_weight_matrix_exact",
    "folding_matrix",
]
