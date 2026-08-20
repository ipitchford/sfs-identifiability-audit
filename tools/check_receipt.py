#!/usr/bin/env python3
"""Fail-closed semantic checks for the generated verification receipt."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--receipt",
        type=Path,
        default=ROOT / "results" / "verification_receipt.json",
    )
    args = parser.parse_args()
    receipt = json.loads(args.receipt.read_text(encoding="utf-8"))
    require(receipt.get("package") == "sfs-identifiability-audit", "wrong package")
    require(receipt.get("version") == "0.3.1-review-candidate", "wrong package version")
    status = receipt.get("status", {})
    require(status.get("assurance_level") == "unrefereed, producer-replayed candidate", "unsafe assurance level")
    require(status.get("creator") == "Anonymous", "creator mismatch")
    require(status.get("publisher_maintainer") == "Ian Pitchford", "publisher/maintainer mismatch")
    absent = set(status.get("absent", []))
    require("independent reproduction by an unaffiliated group" in absent, "independent reproduction must remain absent")

    checks = receipt.get("checks", {})
    require("same_producer_semantic_bridge" in checks, "missing same-producer bridge check")
    require("independent_semantic_bridge" not in checks, "deprecated assurance label returned")
    bridge = checks["same_producer_semantic_bridge"]
    require(bridge["max_abs_disagreement_bottleneck_n12"] < 1e-12, "n=12 bridge disagreement")
    require(bridge["max_abs_disagreement_severe_bottleneck_n30"] < 1e-12, "n=30 bridge disagreement")
    require(bridge["moment_to_sfs_transform_exactly_invertible_n15"] is True, "n=15 transform not certified invertible")
    require(bridge["moment_to_sfs_transform_exactly_invertible_n30"] is True, "n=30 transform not certified invertible")

    controls = checks["mutation_and_negative_controls"]
    require(controls["controls_passed"] == 12, "mutation-control count mismatch")
    require(checks["calendar_collision"]["checks"]["opposite_directional_conclusions"] is True, "calendar collision failed")
    require(checks["folded_sfs"]["all_even_blocks_nonsingular_exact"] is True, "folded rank audit failed")
    null_pair = checks["analytic_null_pair"]
    require(null_pair["global_positivity_certified"] is True, "global positivity not certified")
    require(float(null_pair["max_high_precision_moment_residual"]) < 1e-80, "null-pair residual too large")
    bottleneck = checks["near_equivalent_bottleneck"]
    # NumPy reductions can differ in their last few bits across BLAS/platform
    # combinations.  Keep this tolerance far below any interpretation-relevant
    # scale while allowing the observed macOS/Linux reduction-order difference
    # (1.28e-16 in a 4.70e-08 diagnostic).
    require(
        math.isclose(
            bottleneck["normalised_sfs_total_variation_distance"],
            4.6989062815229465e-08,
            rel_tol=0,
            abs_tol=5e-15,
        ),
        "near-equivalent TV distance drift",
    )
    print("verification receipt: explicit semantic checks passed")


if __name__ == "__main__":
    main()
