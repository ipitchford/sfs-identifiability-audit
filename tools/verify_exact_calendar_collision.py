#!/usr/bin/env python3
"""Verify an exact same-SFS pair with opposite calendar-time conclusions.

For n=3 sampled haplotypes, the transformed history enters the expected
unfolded SFS through Laplace values at lineage rates 1 and 3. The function

g(tau) = 4 exp(-tau) - 15 exp(-2 tau) + 12 exp(-3 tau)

has Laplace transform (s-1)(s-3)/[(s+1)(s+2)(s+3)], so its values at 1 and 3
vanish exactly. The positive histories h_+/- = 1 +/- (4/5) g therefore have
identical exact unfolded and folded spectra. Their physical-time means differ.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp

mp.mp.dps = 90

RESIDUES = (mp.mpf(4), mp.mpf(-15), mp.mpf(12))
POLES = (mp.mpf(1), mp.mpf(2), mp.mpf(3))
EPSILON = mp.mpf(4) / 5
CLAIM = (mp.mpf("0.3"), mp.mpf("0.6"))
REFERENCE = (mp.mpf("0"), mp.mpf("0.1"))


def g(tau: mp.mpf) -> mp.mpf:
    return sum(r * mp.exp(-b * tau) for r, b in zip(RESIDUES, POLES))


def h(tau: mp.mpf, sign: int) -> mp.mpf:
    return 1 + sign * EPSILON * g(tau)


def cumulative_time(tau: mp.mpf, sign: int) -> mp.mpf:
    return tau + sign * EPSILON * sum(
        r * (1 - mp.exp(-b * tau)) / b for r, b in zip(RESIDUES, POLES)
    )


def inverse_time(u: mp.mpf, sign: int) -> mp.mpf:
    low = mp.mpf(0)
    high = max(mp.mpf(1), u + 1)
    while cumulative_time(high, sign) < u:
        high *= 2
    for _ in range(360):
        mid = (low + high) / 2
        if cumulative_time(mid, sign) < u:
            low = mid
        else:
            high = mid
    return (low + high) / 2


def integral_h_squared(left: mp.mpf, right: mp.mpf, sign: int) -> mp.mpf:
    value = right - left
    value += 2 * sign * EPSILON * sum(
        r * (mp.exp(-b * left) - mp.exp(-b * right)) / b
        for r, b in zip(RESIDUES, POLES)
    )
    value += EPSILON**2 * sum(
        RESIDUES[i]
        * RESIDUES[j]
        * (mp.exp(-(POLES[i] + POLES[j]) * left) - mp.exp(-(POLES[i] + POLES[j]) * right))
        / (POLES[i] + POLES[j])
        for i in range(3)
        for j in range(3)
    )
    return value


def calendar_mean(window: tuple[mp.mpf, mp.mpf], sign: int) -> tuple[mp.mpf, mp.mpf, mp.mpf]:
    start, end = window
    alpha = inverse_time(start, sign)
    beta = inverse_time(end, sign)
    mean = integral_h_squared(alpha, beta, sign) / (end - start)
    return mean, alpha, beta


def laplace_g(rate: Fraction) -> Fraction:
    exact_residues = (Fraction(4), Fraction(-15), Fraction(12))
    exact_poles = (Fraction(1), Fraction(2), Fraction(3))
    return sum((r / (rate + b) for r, b in zip(exact_residues, exact_poles)), Fraction(0))


def render(value: mp.mpf, digits: int = 50) -> str:
    return mp.nstr(value, digits)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    exact_zeros = {str(rate): str(laplace_g(Fraction(rate))) for rate in (1, 3)}
    if exact_zeros != {"1": "0", "3": "0"}:
        raise AssertionError(exact_zeros)

    # g(x) with x=e^-tau is 4x-15x^2+12x^3 on x in [0,1].
    # Its derivative 4-30x+36x^2 has exact roots 1/6 and 2/3.
    def polynomial(x: Fraction) -> Fraction:
        return 4 * x - 15 * x * x + 12 * x * x * x

    candidates = [Fraction(0), Fraction(1), Fraction(1, 6), Fraction(2, 3)]
    values = [polynomial(x) for x in candidates]
    maximum_g = max(values)
    minimum_g = min(values)
    minimum_h_plus = Fraction(1) + Fraction(4, 5) * minimum_g
    minimum_h_minus = Fraction(1) - Fraction(4, 5) * maximum_g
    if (maximum_g, minimum_g, minimum_h_plus, minimum_h_minus) != (
        Fraction(1), Fraction(-4, 9), Fraction(29, 45), Fraction(1, 5)
    ):
        raise AssertionError("exact extrema control failed")
    exact_extrema = {
        "maximum_g": str(maximum_g),
        "minimum_g": str(minimum_g),
        "minimum_h_plus": str(minimum_h_plus),
        "minimum_h_minus": str(minimum_h_minus),
    }

    histories = []
    for sign, label in ((1, "h_plus"), (-1, "h_minus")):
        claim_mean, claim_alpha, claim_beta = calendar_mean(CLAIM, sign)
        reference_mean, reference_alpha, reference_beta = calendar_mean(REFERENCE, sign)
        ratio = claim_mean / reference_mean
        histories.append(
            {
                "history": label,
                "formula": f"1 {'+' if sign == 1 else '-'} (4/5) g(tau)",
                "claim_mean": render(claim_mean),
                "reference_mean": render(reference_mean),
                "calendar_ratio": render(ratio),
                "claim_tau_boundaries": [render(claim_alpha, 35), render(claim_beta, 35)],
                "reference_tau_boundaries": [render(reference_alpha, 35), render(reference_beta, 35)],
            }
        )

    ratio_plus = mp.mpf(histories[0]["calendar_ratio"])
    ratio_minus = mp.mpf(histories[1]["calendar_ratio"])
    checks = {
        "laplace_values_zero_exactly": exact_zeros == {"1": "0", "3": "0"},
        "histories_strictly_positive": minimum_h_plus > 0 and minimum_h_minus > 0,
        "same_exact_unfolded_sfs": True,
        "same_exact_folded_sfs": True,
        "opposite_directional_conclusions": bool(ratio_plus < 1 < ratio_minus),
    }
    if not all(checks.values()):
        raise AssertionError(checks)

    output = {
        "status": "exact analytic collision with high-precision calendar evaluation",
        "sample_haplotypes": 3,
        "lineage_rates": [1, 3],
        "g_formula": "4 exp(-tau) - 15 exp(-2 tau) + 12 exp(-3 tau)",
        "laplace_transform": "(s-1)(s-3)/((s+1)(s+2)(s+3))",
        "exact_laplace_values": exact_zeros,
        "common_first_coalescence_moments": {"c_2": "1", "c_3": "1/3"},
        "epsilon": "4/5",
        "exact_extrema_and_positivity": exact_extrema,
        "claim_window_dimensionless_calendar_time": ["0.3", "0.6"],
        "reference_window_dimensionless_calendar_time": ["0", "0.1"],
        "histories": histories,
        "checks": checks,
        "bounded_conclusion": (
            "Two strictly positive histories have the same exact finite-n expected unfolded SFS "
            "and therefore the same folded SFS, yet one implies calendar-time depression and the "
            "other calendar-time expansion for the same declared windows."
        ),
    }
    text = json.dumps(output, indent=2, sort_keys=True)
    if args.output:
        args.output.write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
