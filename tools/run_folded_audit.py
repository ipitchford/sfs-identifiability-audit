#!/usr/bin/env python3
"""Write exact folded-SFS rank and null-pair audit artefacts."""

from __future__ import annotations

import argparse
import csv
import json
from fractions import Fraction
from math import comb
from pathlib import Path

import numpy as np

from sfs_identifiability.folded import (
    fold_sfs,
    folded_null_laplace,
    folded_null_residues,
    folded_rank_certificate,
)
from sfs_identifiability.independent_forward import sfs_weight_matrix_exact


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=30)
    parser.add_argument("--output", type=Path, default=Path("results"))
    args = parser.parse_args()
    if args.max_n < 2:
        raise SystemExit("--max-n must be at least 2")
    args.output.mkdir(parents=True, exist_ok=True)

    rank_rows = []
    for n in range(2, args.max_n + 1):
        certificate = folded_rank_certificate(n)
        rank_rows.append(
            {
                "sample_size_n": n,
                "folded_bins": certificate.folded_bins,
                "even_lineages": ";".join(map(str, certificate.even_lineages)),
                "odd_columns_zero_exact": str(certificate.odd_columns_zero).lower(),
                "even_block_determinant": fraction_text(certificate.even_block_determinant),
                "full_row_rank_exact": str(certificate.full_row_rank).lower(),
            }
        )
    rank_path = args.output / "folded_rank_audit.csv"
    with rank_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=rank_rows[0].keys())
        writer.writeheader()
        writer.writerows(rank_rows)

    n = 5
    rates, poles, residues = folded_null_residues(n, (1, 2, 3))
    moment_change = [
        folded_null_laplace(comb(m, 2), rates, poles) for m in range(2, n + 1)
    ]
    weights = sfs_weight_matrix_exact(n)
    unfolded_change = [
        sum((weight * change for weight, change in zip(row, moment_change)), Fraction(0))
        for row in weights
    ]
    folded_change = fold_sfs(np.asarray(unfolded_change, dtype=object))
    null_record = {
        "sample_size_n": n,
        "rational_laplace_transform": "((s-1)(s-6))/((s+1)(s+2)(s+3))",
        "null_direction": "7 exp(-tau) - 24 exp(-2 tau) + 18 exp(-3 tau)",
        "poles": [fraction_text(value) for value in poles],
        "residues": [fraction_text(value) for value in residues],
        "moment_change_m_2_to_5": [fraction_text(value) for value in moment_change],
        "unfolded_sfs_change": [fraction_text(value) for value in unfolded_change],
        "folded_sfs_change": [fraction_text(Fraction(value)) for value in folded_change],
        "positivity_example": {
            "histories": "h_plus/minus(tau)=1 plus/minus 0.01 g(tau)",
            "global_lower_bound": "0.51",
            "bound_reason": "|g(tau)| <= 7+24+18 = 49",
        },
    }
    null_path = args.output / "folded_null_example_n5.json"
    null_path.write_text(json.dumps(null_record, indent=2) + "\n", encoding="utf-8")

    receipt = {
        "max_sample_size_checked": args.max_n,
        "all_odd_columns_zero_exact": all(row["odd_columns_zero_exact"] == "true" for row in rank_rows),
        "all_even_blocks_nonsingular_exact": all(row["full_row_rank_exact"] == "true" for row in rank_rows),
        "n5_folded_null_exact": all(Fraction(value) == 0 for value in folded_change),
        "outputs": [rank_path.name, null_path.name],
    }
    (args.output / "folded_verification_receipt.json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
