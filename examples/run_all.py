#!/usr/bin/env python3
"""Reproduce all figures, tables and deterministic checks in the package."""

from __future__ import annotations

import json
import hashlib
import os
import platform
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

os.environ.setdefault(
    "MPLCONFIGDIR",
    str(Path(__file__).resolve().parents[1] / ".cache" / "matplotlib"),
)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import mpmath
import numpy as np
import pandas as pd
import scipy
from scipy.optimize import lsq_linear

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from sfs_identifiability.bounds import interval_bounds_with_tv
from sfs_identifiability.independent_forward import (
    IndependentForward,
    exact_invertibility_certificate,
)
from sfs_identifiability.null_pairs import analytic_null_pair
from sfs_identifiability.operators import (
    direct_sfs_grid_operator,
    normalise_sfs,
    piecewise_linear_sfs_operator,
)
from sfs_identifiability.resolution import interval_projection_kernel

FIGURES = ROOT / "figures"
RESULTS = ROOT / "results"
FIGURES.mkdir(exist_ok=True)
RESULTS.mkdir(exist_ok=True)

PURPLE = "#6A3D9A"
TEAL = "#1B9E77"
ORANGE = "#D95F02"
OCHRE = "#B58900"
INK = "#273043"
GREY = "#6B7280"


def save_figure(path: Path) -> None:
    plt.tight_layout()
    plt.savefig(path, dpi=220, bbox_inches="tight")
    plt.close()


def publication_figures(calendar: dict[str, object]) -> dict[str, str]:
    """Regenerate the three reader-facing figures used by the manuscript."""
    tau = np.linspace(0.0, 2.0, 1601)
    g = 4.0 * np.exp(-tau) - 15.0 * np.exp(-2.0 * tau) + 12.0 * np.exp(-3.0 * tau)
    h_plus = 1.0 + 0.8 * g
    h_minus = 1.0 - 0.8 * g

    with plt.rc_context(
        {
            "font.size": 11,
            "axes.titlesize": 13,
            "axes.labelsize": 11,
            "legend.fontsize": 10,
            "xtick.labelsize": 9.5,
            "ytick.labelsize": 9.5,
        }
    ):
        fig, ax = plt.subplots(figsize=(7.4, 4.45))
        ax.plot(tau, h_plus, color=PURPLE, linewidth=2.4, label=r"$h_+(\tau)=1+\frac{4}{5}g(\tau)$")
        ax.plot(tau, h_minus, color=TEAL, linewidth=2.4, label=r"$h_-(\tau)=1-\frac{4}{5}g(\tau)$")
        ax.axhline(1.0, color=GREY, linewidth=1.0, linestyle="--", label="constant reference")
        ax.set(xlim=(0.0, 2.0), ylim=(0.1, 1.9), xlabel=r"Transformed coalescent time $\tau$", ylabel="Relative effective size")
        ax.set_title("Distinct positive histories; identical exact finite expected SFS")
        ax.legend(frameon=False, loc="upper right")
        ax.spines[["top", "right"]].set_visible(False)
        fig.tight_layout()
        fig.savefig(FIGURES / "exact_same_sfs_histories.png", dpi=240, bbox_inches="tight")
        plt.close(fig)

        ratios = {
            str(item["history"]): float(item["calendar_ratio"])
            for item in calendar["histories"]
        }
        fig, ax = plt.subplots(figsize=(7.4, 3.9))
        ax.axvspan(0.0, 1.0, color=PURPLE, alpha=0.055)
        ax.axvspan(1.0, 2.05, color=TEAL, alpha=0.055)
        ax.axvline(1.0, color=INK, linewidth=1.3)
        ax.hlines([1, 0], 1.0, [ratios["h_plus"], ratios["h_minus"]], colors=[PURPLE, TEAL], linewidth=3.0)
        ax.scatter([ratios["h_plus"], ratios["h_minus"]], [1, 0], s=115, color=[PURPLE, TEAL], zorder=3)
        ax.text(ratios["h_plus"] - 0.035, 1, f'{ratios["h_plus"]:.3f}', ha="right", va="center", weight="bold")
        ax.text(ratios["h_minus"] + 0.035, 0, f'{ratios["h_minus"]:.3f}', ha="left", va="center", weight="bold")
        ax.text(0.50, 1.40, "calendar-window\ndepression", ha="center", va="center", color=PURPLE, weight="bold")
        ax.text(1.52, 1.40, "calendar-window\nexpansion", ha="center", va="center", color=TEAL, weight="bold")
        ax.text(1.0, -0.48, "no change", ha="center", va="top", color=INK)
        ax.set_yticks([1, 0], [r"$h_+$", r"$h_-$"])
        ax.set_xlim(0.0, 2.05)
        ax.set_ylim(-0.65, 1.65)
        ax.set_xlabel("Claim-window mean / reference-window mean")
        ax.set_title("The same exact expected SFS permits opposite target values")
        ax.spines[["left", "right", "top"]].set_visible(False)
        ax.tick_params(axis="y", length=0)
        fig.tight_layout()
        fig.savefig(FIGURES / "calendar_conclusion_collision.png", dpi=240, bbox_inches="tight")
        plt.close(fig)

        fig, ax = plt.subplots(figsize=(7.0, 5.7))
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")
        gates = [
            (0.72, PURPLE, "1  Compression", "Does the target vary along an observed-summary fibre?"),
            (0.40, TEAL, "2  Coordinate", "Is the target evaluated in its claimed physical time?"),
            (0.08, OCHRE, "3  Covariance", "Is the surviving contrast large enough at genomic-block scale?"),
        ]
        for y, colour, heading, question in gates:
            box = FancyBboxPatch((0.08, y), 0.84, 0.19, boxstyle="round,pad=0.018,rounding_size=0.018", facecolor=colour, alpha=0.12, edgecolor=colour, linewidth=1.6)
            ax.add_patch(box)
            ax.text(0.13, y + 0.132, heading, color=colour, fontsize=13, weight="bold", va="center")
            ax.text(0.13, y + 0.065, question, color=INK, fontsize=11.2, va="center")
        ax.annotate("", xy=(0.5, 0.61), xytext=(0.5, 0.70), arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.4})
        ax.annotate("", xy=(0.5, 0.29), xytext=(0.5, 0.38), arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.4})
        ax.text(0.5, 0.985, "A demographic narrative is licensed only after all three gates pass", ha="center", va="top", fontsize=12, weight="bold", color=INK)
        fig.tight_layout()
        fig.savefig(FIGURES / "three_identification_gates.png", dpi=240, bbox_inches="tight")
        plt.close(fig)

    return {
        "exact_histories": "figures/exact_same_sfs_histories.png",
        "calendar_collision": "figures/calendar_conclusion_collision.png",
        "identification_gates": "figures/three_identification_gates.png",
    }


def exact_null_demo() -> dict[str, object]:
    result = analytic_null_pair(n=12, tau=np.linspace(0.0, 5.0, 5001), precision=100)
    frame = pd.DataFrame(
        {
            "coalescent_time_tau": result.tau,
            "normalised_null_perturbation": result.perturbation,
            "history_plus": result.history_plus,
            "history_minus": result.history_minus,
        }
    )
    frame.to_csv(RESULTS / "exact_null_pair.csv", index=False)

    plt.figure(figsize=(7.2, 4.5))
    plt.plot(result.tau, result.history_plus, color=PURPLE, linewidth=1.8, label=r"$h_+(\tau)$")
    plt.plot(result.tau, result.history_minus, color=TEAL, linewidth=1.8, label=r"$h_-(\tau)$")
    plt.axhline(1.0, color=GREY, linewidth=0.8, linestyle="--")
    plt.xlim(0.0, 4.0)
    plt.ylim(0.1, 1.9)
    plt.xlabel(r"Coalescent time $\tau$")
    plt.ylabel(r"Transformed population size $h(\tau)=dt/d\tau$")
    plt.title("Distinct positive histories with the same exact finite SFS")
    plt.legend(frameon=False)
    save_figure(FIGURES / "exact_null_pair.png")

    return {
        "sample_size_haplotypes": result.sample_size,
        "sign_changes": result.sign_changes,
        "epsilon": result.epsilon,
        "minimum_history_plus": float(np.min(result.history_plus)),
        "minimum_history_minus": float(np.min(result.history_minus)),
        "max_high_precision_moment_residual": result.max_scaled_moment_residual,
        "global_perturbation_sup_bound": result.global_perturbation_bound,
        "global_positivity_margin": result.positivity_margin,
        "global_positivity_certified": result.positivity_certified,
        "positivity_certificate_method": (
            "Bernstein coefficient hull of the degree-12 polynomial in "
            "x = exp(-tau) on 512 subintervals of [0, 1]"
        ),
    }


def constant_history_sanity_check() -> dict[str, float]:
    n = 30
    edges = np.linspace(0.0, 2.0, 161)
    operator, tail = direct_sfs_grid_operator(n, edges)
    calculated = operator @ np.ones(len(edges) - 1) + tail
    expected = 2.0 / np.arange(1, n)
    error = np.abs(calculated - expected)
    pd.DataFrame(
        {
            "derived_count": np.arange(1, n),
            "calculated_branch_sfs": calculated,
            "classical_2_over_i": expected,
            "absolute_error": error,
        }
    ).to_csv(RESULTS / "constant_history_sanity_check.csv", index=False)
    return {
        "sample_size_haplotypes": n,
        "maximum_absolute_error": float(np.max(error)),
    }


def same_producer_bridge_check() -> dict[str, object]:
    """Cross-validate the generator route against the Tavaré-formula route.

    The second implementation shares no code with operators.py: it uses
    Tavaré's closed-form ancestral-process coefficients and exact rational
    block-size fractions, evaluated in 60-digit arithmetic. Agreement on
    non-constant histories cross-checks the encoded semantic bridge (generator
    orientation, branch-count mapping, frequency indexing and tail), which a
    same-generator numerical integration cannot do. Both implementations were
    produced in one coordinated workflow, so this is not an independent rerun
    or independent reimplementation.
    """
    records: dict[str, float] = {}
    for n, label, edges, history in [
        (
            12,
            "nonconstant_n12",
            np.linspace(0.0, 1.5, 61),
            None,
        ),
        (
            30,
            "nonconstant_n30",
            np.linspace(0.0, 2.0, 161),
            None,
        ),
    ]:
        centres = 0.5 * (edges[:-1] + edges[1:])
        if n == 12:
            history = np.where((centres > 0.5) & (centres < 0.8), 0.15, 1.1)
        else:
            history = np.ones(len(centres))
            history[(centres >= 0.7) & (centres < 0.9)] = 0.1
        operator, tail = direct_sfs_grid_operator(n, edges)
        primary = operator @ history + tail
        forward = IndependentForward.build(n)
        independent = forward.expected_sfs_piecewise_constant(edges, history)
        records[f"max_abs_disagreement_{label}"] = float(
            np.max(np.abs(primary - independent))
        )

    invertible, determinant, condition = exact_invertibility_certificate(30)
    records["moment_to_sfs_transform_exactly_invertible_n30"] = bool(invertible)
    records["moment_to_sfs_transform_float_condition_n30"] = float(condition)
    inv15, _, cond15 = exact_invertibility_certificate(15)
    records["moment_to_sfs_transform_exactly_invertible_n15"] = bool(inv15)
    records["moment_to_sfs_transform_float_condition_n15"] = float(cond15)
    return records


def near_equivalent_bottleneck_demo() -> dict[str, object]:
    n = 30
    edges = np.linspace(0.0, 2.0, 161)
    centres = 0.5 * (edges[:-1] + edges[1:])
    operator, tail = direct_sfs_grid_operator(n, edges)

    severe = np.ones(len(centres))
    severe[(centres >= 0.7) & (centres < 0.9)] = 0.1
    target_sfs = operator @ severe + tail

    # The alternative is a genuinely continuous piecewise-linear history on the
    # grid nodes, evaluated through exact segment integrals, not a
    # gradually varying step function. The curvature penalty is applied to the
    # node values; a declared ridge ladder is reported in full.
    nodes = edges
    linear_operator, linear_tail = piecewise_linear_sfs_operator(n, nodes)
    second_difference = np.diff(np.eye(len(nodes)), n=2, axis=0)
    ridge_ladder = [1e-9, 2.7e-9, 1e-8, 1e-7]
    ladder_records = []
    best = None
    for ridge in ridge_ladder:
        augmented_operator = np.vstack(
            [linear_operator, np.sqrt(ridge) * second_difference]
        )
        augmented_target = np.concatenate(
            [target_sfs - linear_tail, np.zeros(second_difference.shape[0])]
        )
        fit = lsq_linear(
            augmented_operator,
            augmented_target,
            bounds=(0.5, 2.0),
            lsmr_tol=1e-14,
            max_iter=10000,
        )
        if not fit.success:
            raise RuntimeError(f"continuous alternative fit failed: {fit.message}")
        candidate = fit.x
        candidate_sfs = linear_operator @ candidate + linear_tail
        p = normalise_sfs(target_sfs)
        q = normalise_sfs(candidate_sfs)
        tv = float(0.5 * np.sum(np.abs(p - q)))
        record = {
            "ridge": ridge,
            "normalised_sfs_total_variation_distance": tv,
            "max_relative_bin_difference": float(
                np.max(np.abs(candidate_sfs - target_sfs) / target_sfs)
            ),
        }
        ladder_records.append(record)
        if best is None or tv < best["tv"]:
            best = {
                "ridge": ridge,
                "values": candidate,
                "sfs": candidate_sfs,
                "tv": tv,
            }

    smooth_values = best["values"]
    alternative_sfs = best["sfs"]
    ridge = best["ridge"]

    p = normalise_sfs(target_sfs)
    q = normalise_sfs(alternative_sfs)
    kl_pq = float(np.sum(p * np.log(p / q)))
    kl_qp = float(np.sum(q * np.log(q / p)))
    total_variation_sfs = float(0.5 * np.sum(np.abs(p - q)))
    max_relative_bin_difference = float(
        np.max(np.abs(alternative_sfs - target_sfs) / target_sfs)
    )

    forward = IndependentForward.build(n)
    severe_independent = forward.expected_sfs_piecewise_constant(edges, severe)
    smooth_independent = forward.expected_sfs_piecewise_linear(nodes, smooth_values)
    severe_bridge_error = float(np.max(np.abs(severe_independent - target_sfs)))
    smooth_bridge_error = float(
        np.max(np.abs(smooth_independent - alternative_sfs))
    )

    pd.DataFrame(ladder_records).to_csv(
        RESULTS / "near_equivalent_ridge_ladder.csv", index=False
    )
    pd.DataFrame(
        {
            "coalescent_time_tau_node": nodes,
            "continuous_piecewise_linear_alternative": smooth_values,
        }
    ).to_csv(RESULTS / "near_equivalent_alternative_nodes.csv", index=False)
    pd.DataFrame(
        {
            "coalescent_time_tau": centres,
            "severe_bottleneck_history": severe,
        }
    ).to_csv(RESULTS / "near_equivalent_bottleneck_histories.csv", index=False)

    pd.DataFrame(
        {
            "derived_count": np.arange(1, n),
            "severe_expected_branch_sfs": target_sfs,
            "continuous_alternative_expected_branch_sfs": alternative_sfs,
            "severe_normalised_sfs": p,
            "continuous_alternative_normalised_sfs": q,
            "relative_difference": (alternative_sfs - target_sfs) / target_sfs,
        }
    ).to_csv(RESULTS / "near_equivalent_bottleneck_sfs.csv", index=False)

    plt.figure(figsize=(7.2, 4.5))
    plt.step(
        centres,
        severe,
        where="mid",
        color=ORANGE,
        linewidth=2.0,
        label="90% bottleneck (piecewise constant)",
    )
    plt.plot(
        nodes,
        smooth_values,
        color=PURPLE,
        linewidth=2.0,
        label="continuous piecewise-linear alternative ($\\geq 0.5$)",
    )
    plt.xlabel(r"Coalescent time $\tau$")
    plt.ylabel(r"Transformed population size $h(\tau)$")
    plt.title("Very different histories with nearly identical expected SFS")
    plt.ylim(0.0, 1.55)
    plt.legend(frameon=False)
    save_figure(FIGURES / "near_equivalent_bottleneck.png")

    plt.figure(figsize=(7.2, 4.5))
    plt.semilogy(
        np.arange(1, n),
        p,
        marker="o",
        markersize=3.2,
        linewidth=1.4,
        color=ORANGE,
        label="90% bottleneck",
    )
    plt.semilogy(
        np.arange(1, n),
        q,
        marker="x",
        markersize=3.2,
        linewidth=1.2,
        color=PURPLE,
        label="continuous alternative",
    )
    plt.xlabel("Derived allele count")
    plt.ylabel("Normalised expected SFS")
    plt.title("The expected spectra are visually indistinguishable")
    plt.legend(frameon=False)
    save_figure(FIGURES / "near_equivalent_sfs.png")

    return {
        "sample_size_haplotypes": n,
        "alternative_representation": (
            "continuous piecewise-linear history on the 161 grid nodes, "
            "evaluated through exact segment integrals"
        ),
        "severe_minimum": float(np.min(severe)),
        "alternative_minimum": float(np.min(smooth_values)),
        "alternative_maximum": float(np.max(smooth_values)),
        "alternative_total_variation": float(
            np.sum(np.abs(np.diff(smooth_values)))
        ),
        "max_relative_sfs_bin_difference": max_relative_bin_difference,
        "normalised_sfs_total_variation_distance": total_variation_sfs,
        "kl_severe_to_alternative_nats_per_independent_segregating_site": kl_pq,
        "kl_alternative_to_severe_nats_per_independent_segregating_site": kl_qp,
        "independent_segregating_sites_per_expected_log_likelihood_ratio_one": (
            float(1.0 / kl_pq)
        ),
        "kl_interpretation": (
            "reciprocal KL is the number of independent segregating sites at "
            "which the expected log-likelihood ratio equals one under the "
            "stated model; it is not a power calculation or a genome-length "
            "requirement"
        ),
        "ridge_selected": ridge,
        "ridge_ladder": ladder_records,
        "independent_bridge_max_error_severe": severe_bridge_error,
        "independent_bridge_max_error_alternative": smooth_bridge_error,
    }


def resolution_demo() -> dict[str, object]:
    ridge_ladder = [1e-8, 1e-6, 1e-4, 1e-2]
    headline_ridge = 1e-6
    rows: list[dict[str, float | str]] = []
    for label, interval in [("recent", (0.02, 0.08)), ("ancient", (0.8, 1.2))]:
        for ridge in ridge_ladder:
            result = interval_projection_kernel(
                30,
                interval,
                horizon=2.0,
                ridge=ridge,
            )
            rows.append(
                {
                    "label": label,
                    "interval_left": interval[0],
                    "interval_right": interval[1],
                    "ridge": ridge,
                    "squared_kernel_error": result.squared_kernel_error,
                    "coefficient_norm": result.coefficient_norm,
                    "kernel_integral": result.kernel_integral,
                    "negative_mass": result.negative_mass,
                    "covariance_convention": "identity (didactic)",
                }
            )
            if ridge == headline_ridge:
                pd.DataFrame(
                    {
                        "coalescent_time_tau": result.tau,
                        "target_weight": result.target,
                        "realised_resolution_kernel": result.kernel,
                    }
                ).to_csv(RESULTS / f"{label}_resolution_kernel.csv", index=False)

                plt.figure(figsize=(7.2, 4.5))
                plt.plot(
                    result.tau,
                    result.target,
                    color=GREY,
                    linewidth=1.4,
                    linestyle="--",
                    label="target interval average",
                )
                plt.plot(
                    result.tau,
                    result.kernel,
                    color=TEAL if label == "recent" else PURPLE,
                    linewidth=2.0,
                    label="finite-SFS resolution kernel",
                )
                plt.axhline(0.0, color=INK, linewidth=0.6)
                plt.xlabel(r"Coalescent time $\tau$")
                plt.ylabel("Weight")
                plt.title(
                    f"{label.capitalize()} interval, identity-covariance "
                    f"didactic example (ridge $10^{{-6}}$)"
                )
                plt.legend(frameon=False)
                save_figure(FIGURES / f"{label}_resolution_kernel.png")

    pd.DataFrame(rows).to_csv(RESULTS / "resolution_summary.csv", index=False)
    headline = {
        row["label"]: row for row in rows if row["ridge"] == headline_ridge
    }
    return {
        "covariance_convention": (
            "identity penalty; didactic illustration only. An empirical audit "
            "must replace identity with a genomic-block or model-based "
            "covariance estimate."
        ),
        "ridge_ladder": rows,
        "headline": headline,
    }


def complexity_sensitivity_demo() -> dict[str, object]:
    n = 15
    edges = np.linspace(0.0, 2.0, 61)
    reference = np.ones(60)
    interval = (0.8, 1.2)
    budgets = [0.5, 1.0, 2.0, 5.0, 10.0, 20.0, 40.0, 80.0, 200.0]
    records = []
    extremal_to_save = {2.0, 10.0, 80.0}
    for budget in budgets:
        result = interval_bounds_with_tv(
            n,
            edges,
            reference,
            interval,
            tv_budget=budget,
            lower_bound=0.05,
            upper_bound=20.0,
        )
        records.append(
            {
                "tv_budget": budget,
                "lower_bound_on_interval_average": result.lower,
                "upper_bound_on_interval_average": result.upper,
                "certified_outer_lower": result.certified_lower,
                "certified_outer_upper": result.certified_upper,
                "identified_set_width": result.upper - result.lower,
                "dual_gap_lower": result.dual_gap_lower,
                "dual_gap_upper": result.dual_gap_upper,
                "retained_rank": result.retained_rank,
                "nominal_rank": result.nominal_rank,
                "solver_agreement_lower": result.solver_agreement_lower,
                "solver_agreement_upper": result.solver_agreement_upper,
                "moment_residual_lower": result.equality_residual_lower,
                "moment_residual_upper": result.equality_residual_upper,
            }
        )
        if budget in extremal_to_save:
            centres = 0.5 * (edges[:-1] + edges[1:])
            pd.DataFrame(
                {
                    "coalescent_time_tau": centres,
                    "lower_extremal_history": result.lower_history,
                    "upper_extremal_history": result.upper_history,
                }
            ).to_csv(
                RESULTS / f"tv_{budget:g}_extremal_histories.csv", index=False
            )

    frame = pd.DataFrame(records)
    frame.to_csv(RESULTS / "complexity_sensitivity.csv", index=False)

    x = frame["tv_budget"].to_numpy()
    lower = frame["lower_bound_on_interval_average"].to_numpy()
    upper = frame["upper_bound_on_interval_average"].to_numpy()
    plt.figure(figsize=(7.2, 4.5))
    plt.fill_between(x, lower, upper, color=PURPLE, alpha=0.18, label="certified identified set (60-cell class)")
    plt.plot(x, lower, color=PURPLE, linewidth=1.7)
    plt.plot(x, upper, color=ORANGE, linewidth=1.7)
    plt.axhline(1.0, color=TEAL, linewidth=1.4, linestyle="--", label="reference average")
    plt.xscale("log")
    plt.xlabel("Allowed total variation of the history")
    plt.ylabel(r"Mean $h(\tau)$ over $\tau\in[0.8,1.2]$")
    plt.title("Historical claims widen as the admissible model class expands")
    plt.legend(frameon=False)
    save_figure(FIGURES / "complexity_sensitivity.png")

    return {
        "sample_size_haplotypes": n,
        "grid_cells": len(reference),
        "target_interval": list(interval),
        "records": records,
    }


def grid_ladder_demo() -> dict[str, object]:
    """Declared grid ladder: the discrete class expands under refinement.

    Each rung is sharp for its own grid class and, because nested grids nest
    the piecewise-constant classes, the intervals grow monotonically towards
    the continuous bounded-variation limit. The 60-cell rung is the headline
    reported in the manuscript; it is an inner approximation of the continuous
    class and an outer bound for its own discrete class.
    """
    n = 15
    interval = (0.8, 1.2)
    records = []
    for budget in (0.5, 200.0):
        for cells in (30, 60, 90, 120, 180):
            edges = np.linspace(0.0, 2.0, cells + 1)
            result = interval_bounds_with_tv(
                n,
                edges,
                np.ones(cells),
                interval,
                tv_budget=budget,
            )
            records.append(
                {
                    "tv_budget": budget,
                    "grid_cells": cells,
                    "lower": result.lower,
                    "upper": result.upper,
                    "certified_outer_lower": result.certified_lower,
                    "certified_outer_upper": result.certified_upper,
                    "retained_rank": result.retained_rank,
                    "nominal_rank": result.nominal_rank,
                    "rank_tolerance": result.rank_tolerance,
                    "dropped_direction_compatibility": result.dropped_compatibility,
                    "dual_gap_lower": result.dual_gap_lower,
                    "dual_gap_upper": result.dual_gap_upper,
                    "solver_agreement_lower": result.solver_agreement_lower,
                    "solver_agreement_upper": result.solver_agreement_upper,
                }
            )
    frame = pd.DataFrame(records)
    frame.to_csv(RESULTS / "grid_ladder.csv", index=False)
    return {"records": records}


def run_pytest_suite(paths: list[Path], *, inherited_env: dict[str, str] | None = None) -> int:
    """Run pytest with deterministic presentation and return its JUnit test count.

    The count comes from structured JUnit XML, never from pytest's coloured
    human-readable summary. Third-party plugin autoload is disabled so host
    startup configuration cannot change the release gate.
    """
    environment = dict(os.environ if inherited_env is None else inherited_env)
    environment.pop("FORCE_COLOR", None)
    environment.update(
        {
            "NO_COLOR": "1",
            "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1",
            "PYTHONPATH": str(SRC),
        }
    )
    with tempfile.TemporaryDirectory(prefix="sfs-pytest-") as temporary:
        report = Path(temporary) / "junit.xml"
        completed = subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                *(str(path) for path in paths),
                "-q",
                "--no-header",
                "--color=no",
                f"--junitxml={report}",
            ],
            capture_output=True,
            text=True,
            env=environment,
            check=False,
        )
        if completed.returncode != 0:
            diagnostic = (completed.stdout + "\n" + completed.stderr)[-1000:]
            raise RuntimeError(f"pytest suite did not pass:\n{diagnostic}")
        root = ET.parse(report).getroot()
        suites = [root] if root.tag == "testsuite" else list(root.findall("testsuite"))
        count = sum(int(suite.attrib.get("tests", "0")) for suite in suites)
        failures = sum(int(suite.attrib.get("failures", "0")) for suite in suites)
        errors = sum(int(suite.attrib.get("errors", "0")) for suite in suites)
        skipped = sum(int(suite.attrib.get("skipped", "0")) for suite in suites)
        if count <= 0 or failures or errors or skipped:
            raise RuntimeError(
                "unexpected JUnit result: "
                f"tests={count}, failures={failures}, errors={errors}, skipped={skipped}"
            )
        return count


def mutation_controls_check() -> dict[str, object]:
    """Run the mutation and negative-control suite and record the outcome."""
    paths = [
        ROOT / "tests" / "test_mutation_controls.py",
        ROOT / "tests" / "test_calendar_mutation_controls.py",
    ]
    passed_count = run_pytest_suite(paths)
    return {
        "command": "python -m pytest tests/test_mutation_controls.py tests/test_calendar_mutation_controls.py",
        "test_cases_passed": passed_count,
        "hostile_controls_passed": passed_count - 1,
        "controls": [
            "transposed generator detected",
            "altered coalescence rate detected",
            "perturbed branch counts detected",
            "frequency-index offset detected",
            "omitted tail detected",
            "corrupted bound history detected",
            "zero-budget negative control collapses interval",
            "corrupted null-pair residue detected",
            "corrupted exact Laplace receipt rejected",
            "corrupted calendar ratio rejected",
            "swapped history labels rejected",
        ],
    }


def calendar_collision_check() -> dict[str, object]:
    """Regenerate and validate the exact expected-SFS calendar collision."""
    output = RESULTS / "exact_calendar_collision.json"
    subprocess.run(
        [sys.executable, str(ROOT / "tools" / "verify_exact_calendar_collision.py"), "--output", str(output)],
        cwd=ROOT,
        check=True,
        stdout=subprocess.DEVNULL,
    )
    subprocess.run(
        [sys.executable, str(ROOT / "tools" / "check_calendar_collision.py"), "--receipt", str(output)],
        cwd=ROOT,
        check=True,
        stdout=subprocess.DEVNULL,
    )
    return json.loads(output.read_text(encoding="utf-8"))


def folded_sfs_check() -> dict[str, object]:
    """Regenerate the exact folded-SFS rank and null-direction receipts."""
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools" / "run_folded_audit.py"),
            "--max-n",
            "30",
            "--output",
            str(RESULTS),
        ],
        cwd=ROOT,
        check=True,
        stdout=subprocess.DEVNULL,
        env={**os.environ, "PYTHONPATH": str(SRC)},
    )
    return json.loads(
        (RESULTS / "folded_verification_receipt.json").read_text(encoding="utf-8")
    )


def main() -> None:
    lock_bytes = (ROOT / "requirements.lock").read_bytes()
    receipt = {
        "package": "sfs-identifiability-audit",
        "version": "0.3.3-candidate",
        "date": "2026-08-20",
        "scope": {
            "population_model": "single panmictic population",
            "genealogy": "neutral Kingman coalescent",
            "mutation_model": "infinite sites for the standard unfolded SFS",
            "time_scale": "dimensionless coalescent time",
            "tail_assumption_in_grid_examples": "unit transformed size after final grid edge",
        },
        "status": {
            "assurance_level": "unrefereed, producer-replayed candidate",
            "creator": "Anonymous",
            "publisher_maintainer": "Ian Pitchford",
            "ai_contribution": "AI-assisted producer workflow under human direction; provenance contribution, not external review or independent reproduction",
            "absent": [
                "independent reproduction by an unaffiliated group",
                "specialist proof review",
                "systematic bibliographic priority review",
                "formal verification",
                "empirical data audit",
            ],
        },
        "software": {
            "interpreter": sys.executable,
            "python": platform.python_version(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "pandas": pd.__version__,
            "matplotlib": matplotlib.__version__,
            "mpmath": mpmath.__version__,
            "platform": platform.platform(),
            "requirements_lock_sha256": hashlib.sha256(lock_bytes).hexdigest(),
            "pytest_environment": {
                "color": "disabled",
                "third_party_plugin_autoload": "disabled",
            },
        },
        "command_outcomes": {
            "launcher": "completed-to-receipt-write",
            "mutation_control_subprocess": "passed",
        },
        "checks": {},
    }
    receipt["checks"]["constant_history_sfs"] = constant_history_sanity_check()
    receipt["checks"]["same_producer_semantic_bridge"] = same_producer_bridge_check()
    receipt["checks"]["analytic_null_pair"] = exact_null_demo()
    receipt["checks"]["calendar_collision"] = calendar_collision_check()
    receipt["checks"]["publication_figures"] = publication_figures(
        receipt["checks"]["calendar_collision"]
    )
    receipt["checks"]["folded_sfs"] = folded_sfs_check()
    receipt["checks"]["mutation_and_negative_controls"] = mutation_controls_check()

    (RESULTS / "verification_receipt.json").write_text(
        json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps(receipt["checks"], indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
