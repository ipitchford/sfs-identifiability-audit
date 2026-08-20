## Plain-English summary

A finite site-frequency spectrum records only finitely many averages of a
population history. This candidate shows exactly why a sharp question about a
fixed calendar-time window can remain unanswered even when the expected
spectrum is known without sampling error. It covers unfolded and folded
spectra and gives two positive histories with the same expected spectrum but
opposite calendar-target conclusions.

## The central claim or finding

Under the stated neutral one-population Kingman, infinite-sites, fixed-scale
and common-known-tail model, no finite exact expected SFS identifies a sharp
calendar-window mean or a ratio of two distinct window means over the declared
broad positive history class. The explicit three-haplotype pair has ratios
approximately 0.441 and 1.794 for the same dimensionless windows.

This is an expected-summary theorem. It is not a general equality-of-linked-
genome-laws theorem and it does not decide whether an ancient human bottleneck
occurred.

## How the result works

The analysis separates three gates:

1. The target must be constant on every state producing the same observation.
2. A calendar target must use each history's inverse coalescent-time map.
3. Any surviving contrast must remain distinguishable under the declared
   covariance and decision rule.

At a constant history, a sharp calendar-window mean has a step-function
derivative weight. A finite expected SFS observes only a finite span of
continuous exponential kernels. Projecting the step function away from that
span produces an observation-null perturbation that changes the target. A
variable-composition lemma makes this argument valid for essentially bounded
perturbations, including windows beginning at time zero.

## What is classical, and what is offered here

Earlier work goes further than the former release wording acknowledged. Myers,
Fefferman and Patterson (2008) explicitly separate calendar and genetic time,
construct positive same-spectrum histories and interpret the observable as
exponential projections. Bhaskar and Song (2014) give the finite Laplace
coordinates, their bridge to the expected SFS, scale equivalence and folded
parity. This candidate therefore makes no first-discovery claim. It combines
those ingredients into a narrower target-specific package with:

- an exact target/fibre formulation;
- the history-dependent calendar-time derivative;
- a sharp-window non-identification theorem;
- an explicit positive same-spectrum/opposite-target pair;
- an estimand-level folded theorem for essentially bounded weights; and
- a calibrated separation between exact fibres and first-order information.

The sharp-window formulation is classified as a bridge-level synthesis after a
formula-first, target-specific audit, not as established global novelty. The
search was non-systematic; its fingerprints, queries and dispositions are
shipped in `PRIORITY_TARGET.yaml` and `PRIORITY_SEARCH.md`.

## Evidence and audit trail

The public package is intended to contain the accessible manuscript, PDF,
source, exact receipts and fail-closed checkers. Producer replay covers the
exact calendar collision, folded parity and rank through sample size 30, two
same-producer implementations of the SFS bridge, and 11 hostile controls plus
one clean comparison. The replay runner disables terminal colour and
third-party pytest plugin autoload and obtains test counts from JUnit XML.

The 20 August review found no fatal defect in the central theorem, independently
recalculated the exact three-haplotype construction, and imposed a release hold
for bounded proof, lineage and replay repairs. The review is preserved as
third-party material, but its author identity and specialist credentials have
not been verified; it is not labelled peer review or verified specialist
review.

## What the result does not establish

It does not establish equality of complete linked-sequence laws,
history-dependent covariances or higher moments. It contains no reconstructible
joint-SFS numerical example, no human-data reanalysis, no empirical block
covariance and no verdict on the 813–930 ka bottleneck. It has not been formally
verified, independently reimplemented, rerun by an unaffiliated group or
subjected to a systematic bibliographic priority review. It has undergone a
bounded formula-first audit whose direct collisions are disclosed above.

## Relationship to earlier work

Version 0.3.3 is an additive successor to the historical v0.2.1 release and
frozen unpublished v0.3.2 candidate. It supersedes the unpublished
v0.3.1 review bytes by completing
the calendar-composition proof, bounding the folded-theorem weight, correcting
the population-genetic source bridge, removing unsupported predecessor claims
and hardening replay. Historical tags, DOI records and correction evidence are
not rewritten.

## Who should care, and why

| Audience | Potential use | Required caution |
| --- | --- | --- |
| Population geneticists | Audit which historical target an SFS analysis actually identifies. | The theorem uses a broad one-population expected-summary class, not every applied model. |
| Statisticians and inverse-problems researchers | Apply fibre factorisation and target-specific information to compressed observations. | First-order null directions are not automatically exact nonlinear collisions. |
| Empirical demographic analysts | Design matched covariance and augmentation studies before interpreting a fitted curve. | No human genomic data are reanalysed in this package. |
| Reviewers | Recompute the exact pair and attack the remaining model and priority boundaries. | Producer replay is not independent reproduction. |

## How to reproduce the recorded checks

From a clean extraction with Python 3:

```sh
python3 -m venv .venv
.venv/bin/python3 -m pip install -r requirements.lock
.venv/bin/python3 -m pip install -e .
PYTHONPATH=src .venv/bin/python3 examples/run_all.py
PYTHONPATH=src .venv/bin/python3 -m pytest -q --color=no
PYTHONPATH=src .venv/bin/python3 -O examples/run_all.py
PYTHONPATH=src .venv/bin/python3 -O tools/check_receipt.py
```

## The most valuable next projects

The highest-value next steps are a verified population-genetics review, a
functional-analysis/statistics review, an unaffiliated clean-archive rerun and
a systematic citation-graph review. Empirically, the useful test is a prospectively
frozen matched-data comparison with genomic-block covariance and declared
linked or external augmentation. A joint-SFS numerical illustration should be
added only with complete model, covariance and search lineage.

## What is in the public package

The public package contains the final candidate manuscript and PDF, current
claim ledger, exact calendar and folded receipts, source and tests, both review
records and responses, component-level licensing, provenance, environment lock
and complete SHA-256 inventory. It contains no personal-channel media. The
immutable tag `v0.3.3-candidate` and version DOI `10.5281/zenodo.22029532` bind
the additive correction without rewriting the historical release.
