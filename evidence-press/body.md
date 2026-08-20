## Plain-English summary

A finite site-frequency spectrum records only finitely many averages of a
population history. This candidate identifies exactly which *linear questions*
about history can be answered from the exact expected spectrum, and which
cannot. It covers unfolded spectra, folded spectra, and an explicit collision
in which two positive histories have the same finite expected spectrum but
opposite answers to a calendar-time target.

## The central claim

Under the neutral, single-population, variable-size Kingman coalescent and the
regularity conditions stated in the paper, the expected unfolded spectrum is a
finite linear transform of Laplace-type summaries of the time-changed history.
A bounded linear target is identified on the declared history class exactly
when its kernel lies in the span of the observation kernels. With ancestral
state unknown, folding keeps exactly the even part of that kernel span.

This is a statement about the **exact finite expected summary**. It is not, by
itself, a statement about the complete linked-genome data law.

## How the result works

The package separates three questions that are often conflated:

1. Does the expected summary change in a direction?
2. Does a stated observation model turn that change into statistical
   information?
3. Is a historical target constant over every history with the same expected
   summary?

The first two are local questions. The third is an exact fibre question. A
zero Jacobian direction proves loss of first-order information, but does not
alone prove an exact collision; the paper includes the scalar map
`theta -> theta^3` as a counterexample to that inference.

## What is established

- A finite-dimensional identification theorem for linear historical targets
  from the exact expected unfolded spectrum.
- A folded-spectrum extension: a target is identified precisely when its even
  kernel belongs to the folded observation span.
- An explicit pair of positive, piecewise-defined histories with identical
  finite expected spectra and opposite calendar-target signs.
- A constant-history `L-infinity` directional derivative and symmetric
  perturbation expansion supporting the local tangent calculation.
- A finite coalescence-moment-to-expected-SFS bridge with its population-
  genetic assumptions made explicit.
- Complete-law corollaries only for the three observation models actually
  specified in the paper: independent Poisson, conditional multinomial, and
  fixed-common-covariance Gaussian experiments.

## Evidence in the package

The frozen candidate contains the paper, source, exact rational receipts,
figures, and executable checks. Producer-side replay currently passes 119
tests, 12 hostile mutation or negative controls, exact folded-rank checks for
sample sizes 2 through 30, and ordinary and optimised-Python semantic receipt
checks. A second coalescence-to-SFS implementation agrees with the primary
route to floating-point precision. Both routes were produced in the same
workflow, so this is implementation diversity rather than independent
reproduction.

## What is not established

The candidate has not been peer reviewed, formally verified, rerun by an
unaffiliated group, or assessed for bibliographic priority. Passing replay and
mutation controls establishes bounded package integrity; it does not establish
the truth, novelty, or importance of the theorem.

The package does not establish whether a particular ancient human bottleneck
occurred. Earlier empirical material remains in the lineage record as a
model-conditional and actively disputed application, not as a headline result
of this successor.

## Relationship to the earlier release

Version 0.3.1 is proposed as an additive successor to v0.2.1. It accepts and
repairs all seven must-fix findings in the 19 August 2026 adversarial review.
The historical record remains available, but its scholarly author attribution,
personal-channel video, expected-summary wording, Jacobian claim, and empirical
claim boundary are not carried forward.

## Who should use it

| Reader | Appropriate use |
| --- | --- |
| Population geneticist | Inspect the operator bridge, history class, and folded/unfolded conclusions. |
| Inverse-problems researcher | Review the fibre theorem, tangent distinction, and target-space characterisation. |
| Empirical analyst | Use the three-gate checklist before interpreting a fitted demographic curve. |
| Reviewer | Recompute the exact receipts and attack the remaining assumption and priority boundaries. |

## Reproduce the candidate

From a clean extraction with Python 3, create the pinned environment and run:

```sh
python3 -m venv .venv
.venv/bin/python3 -m pip install -r requirements.lock
PYTHONPATH=src .venv/bin/python3 examples/run_all.py
PYTHONPATH=src .venv/bin/python3 tools/check_receipt.py
PYTHONPATH=src .venv/bin/python3 -m pytest -q
PYTHONPATH=src .venv/bin/python3 -O examples/run_all.py
PYTHONPATH=src .venv/bin/python3 -O tools/check_receipt.py
```

## The next useful reviews

The highest-value next steps are an unaffiliated clean-room rerun, a specialist
review of the population-genetic operator bridge and function-space
assumptions, and a systematic priority search for the exact target-space
characterisations. A proof-assistant formalisation would add a different kind
of assurance after those scientific reviews.

## Proposed release package

The review target is `0.3.1-review-candidate`, scholarly creator `Anonymous`,
with no video or other personal-channel media. A new version DOI, immutable
GitHub tag, PDF URL, archive URL, and final publication date must be bound only
after final approval.
