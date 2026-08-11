# SFS Identifiability Audit v0.2.0

**Status: anonymous, unrefereed, producer-replayed candidate.** Deterministic
producer replay with mutation and negative controls and an independent
same-producer reimplementation of the coalescence-to-SFS bridge. Not
independently reproduced by an unaffiliated group, not specialist-reviewed,
not priority-reviewed, not formally verified; no empirical data audit.

This package completes a theorem-led research programme on what a finite
site-frequency spectrum (SFS) can and cannot identify about a single
population's size history under the neutral, panmictic Kingman coalescent.

Version 0.2.0 repairs the numerical assurance of v0.1.0 after external
review: the partial-identification bounds are now rank-reduced and carry
high-precision dual certificates with a declared grid ladder (the v0.1.0
interval endpoints are superseded), the forward operator is cross-validated by
a genuinely independent Tavare-formula implementation with eight mutation and
negative controls, the near-equivalent alternative history is genuinely
continuous (piecewise linear, exact segment integrals), and the analytic null
pair carries a global positivity certificate.

## Main result

In coalescent time, write `h(tau)=dt/dtau`. A sample of `n` haplotypes supplies
only the Laplace-transform values

`c_m = integral h(tau) exp[-choose(m,2) tau] dtau`, `m=2,...,n`.

Over a broad positive function class, a bounded linear historical functional
on a finite horizon is point-identified by the exact finite-n expected SFS if
and only if its weight lies in the span of those `n-1` exponential kernels.
This turns the familiar non-identifiability result into an exact description
of the finite-SFS estimand space.

## Contents

- `manuscript/sfs_identifiability_audit.pdf`: proof, evidence review, protocol,
  limitations and a literature stress test of the human-bottleneck dispute.
- `src/sfs_identifiability/`: stable SFS operators (piecewise-constant and
  piecewise-linear), exact null pairs with a global positivity certificate,
  resolution kernels, certified partial-identification bounds, and the
  independent Tavare-formula forward bridge (`independent_forward.py`).
- `examples/run_all.py`: reproduces every table and figure, runs the control
  suite, and writes the verification receipt.
- `tests/`: 23 deterministic checks, including the independent-bridge
  cross-validation and eight mutation and negative controls.
- `results/verification_receipt.json`: machine-readable verification summary.
- `results/producer_self_review.md`: the producer-side self-review (not an
  external review).
- `requirements.lock`: exact pinned dependency versions used for the frozen
  replay.

## Reproduce

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.lock
pip install -e .
python examples/run_all.py
PYTHONPATH=src pytest -q
```

The examples use dimensionless coalescent time. They do not calibrate a
particular species, mutation rate or generation time.

## Interpretive labels

The manuscript recommends five labels:

1. **SFS-identified**: a declared finite-kernel functional.
2. **Partially identified**: a bound over an explicit admissible class.
3. **Class-identified**: unique only inside a chosen model family or prior.
4. **Externally corroborated**: supported by linked or independent data.
5. **Narrative-only**: a historical detail that does not survive the audit.

## Status

The linear-functional theorem and analytic null construction are proved in the
manuscript and checked computationally. The resolution-kernel and linear-
programming procedures are constructive proposals assembled from standard
inverse-problem tools; the closest antecedents (Polanski-Kimmel expected-SFS
expressions, CubSFS, mushi) are cited and compared in the manuscript. No claim
of bibliographic novelty is made without a specialist novelty review.
