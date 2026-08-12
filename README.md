# SFS Identifiability Audit v0.2.1

**Status: unrefereed, producer-replayed candidate.** Ian Pitchford is the named
scholarly creator; AI-agent contributions are recorded in `PROVENANCE.md`.
Deterministic producer replay includes mutation and negative controls and a
separately written Tavaré-formula route. Both routes were produced in the same
coordinated workflow, so this is internal implementation diversity, not
independent reproduction or independent reimplementation. The package is not
specialist-reviewed, priority-reviewed or formally verified; no empirical data
audit is included in this theorem package.

This package completes a theorem-led research programme on what a finite
site-frequency spectrum (SFS) can and cannot identify about a single
population's size history under the neutral, panmictic Kingman coalescent.

Version 0.2.1 corrects the assurance terminology and provenance of v0.2.0
without changing its theorem or numerical outputs. Version 0.2.0 repaired the
numerical assurance of v0.1.0 after two unarchived model critiques: the
partial-identification bounds are rank-reduced and carry
high-precision dual certificates with a declared grid ladder (the v0.1.0
interval endpoints are superseded), the forward operator is cross-validated by
a distinct same-producer Tavaré-formula implementation with eight mutation and
negative controls, the near-equivalent alternative history is
continuous (piecewise linear, exact segment integrals), and the analytic null
pair carries a global positivity certificate.

The historical v0.2.0 tag and DOI remain public. See `CORRECTIONS.md` for the
additive supersession record and `ASSURANCE.md` for the exact evidence vector.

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
  separately implemented Tavaré-formula forward bridge
  (`independent_forward.py`; the historical module name is retained for API
  compatibility and does not assert actor independence).
- `examples/run_all.py`: reproduces every table and figure, runs the control
  suite, and writes the verification receipt.
- `tests/`: 23 deterministic checks, including the same-producer bridge
  cross-validation and eight mutation and negative controls.
- `results/verification_receipt.json`: machine-readable verification summary.
- `results/producer_self_review.md`: the producer-side self-review (not an
  external or specialist review).
- `STATUS.md`, `ASSURANCE.md`, `PROVENANCE.md`, `CORRECTIONS.md`, `AI_INDEX.md`
  and `CLAIMS.json`: machine- and human-readable status and correction records.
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
PYTHONPATH=src python -O examples/run_all.py
python -O tools/check_receipt.py
python tools/package_manifest.py
```

The examples use dimensionless coalescent time. They do not calibrate a
particular species, mutation rate or generation time.

## Interpretive labels

The manuscript recommends five labels:

1. **SFS-identified**: a declared finite-kernel functional.
2. **Partially identified**: a bound over an explicit admissible class.
3. **Class-identified**: unique only inside a chosen model family or prior.
4. **Externally corroborated**: supported by a linked external evidence source
   whose actor and provenance are stated.
5. **Narrative-only**: a historical detail that does not survive the audit.

## Status

The linear-functional theorem and analytic null construction are proved in the
manuscript and checked computationally. The resolution-kernel and linear-
programming procedures are constructive proposals assembled from standard
inverse-problem tools; the closest antecedents (Polanski-Kimmel expected-SFS
expressions, CubSFS, mushi) are cited and compared in the manuscript. No claim
of bibliographic novelty is made without a specialist novelty review.

The linked stage-two bottleneck audit is a separate package. Its error-model
form and parameter ladders were informed by stage-one rejection diagnostics on
the same nine spectra; no real-data interval endpoint had been computed before
the A2 freeze. Its reported intervals are therefore setting-conditional, not a
model-free adjudication of human population history.
