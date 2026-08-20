# What a Finite Expected Spectrum Can Identify

**Version 0.3.3 publication candidate — 20 August 2026.** The scholarly creator is
**Anonymous**. Ian Pitchford is recorded only as research director, repository
maintainer and publisher in `PROVENANCE.md`.

Version DOI: [10.5281/zenodo.22029532](https://doi.org/10.5281/zenodo.22029532).
The immutable source release is
[`v0.3.3-candidate`](https://github.com/ipitchford/sfs-identifiability-audit/releases/tag/v0.3.3-candidate).

This unrefereed candidate gives a bounded identification result for the exact
expected site-frequency spectrum (SFS). Under the stated neutral,
single-population Kingman and infinite-sites assumptions, a finite unfolded
expected SFS observes a finite span of exponential coalescence kernels. A sharp
calendar-window target lies outside that span over the declared broad positive
history class. The package supplies an exact positive pair with the same
expected SFS and calendar ratios on opposite sides of one.

Version 0.3.3 also integrates the folded-SFS theorem: the exact unnormalised
folded expected SFS is equivalent to the even coalescence moments, so its
identified linear functionals with essentially bounded weights are exactly the
corresponding even-kernel span. An exact five-haplotype direction changes the unfolded expected spectrum
while leaving the folded expected spectrum unchanged.

The result concerns an oracle expected summary. It does not assert equality of
linked sequence laws, history-dependent count covariances or higher moments,
and it does not adjudicate the proposed 813–930 ka human bottleneck.

## Read first

- `manuscript/what_finite_expected_spectrum_can_identify.pdf` — publication PDF.
- `manuscript/what_finite_expected_spectrum_can_identify.md` — accessible source.
- `CLAIMS.json` — claim boundaries and evidence links.
- `CITATION_AUDIT.md`, `PRIORITY_TARGET.yaml` and `PRIORITY_SEARCH.md` —
  primary-source bridge verification and the formula-first priority audit.
- `reviews/REVIEW_2026-08-20.md` and `RESPONSE_TO_REVIEW_2026-08-20.md` — final frozen review and disposition.
- `reviews/REVIEW_2026-08-19.md` and `RESPONSE_TO_REVIEW.md` — earlier review and repair record.
- `ASSURANCE.md`, `STATUS.md`, `PROVENANCE.md` and `CORRECTIONS.md` — status and lineage.

## Reproduce

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.lock
python3 -m pip install -e .
python3 examples/run_all.py
PYTHONPATH=src python3 -m pytest -q
PYTHONPATH=src python3 -O examples/run_all.py
python3 -O tools/check_receipt.py
tools/build_manuscript.sh
python3 tools/package_manifest.py
```

The launcher uses `python3` deliberately; the v0.3.0 intake archive advertised
`python` and failed on this Mac before its scientific replay began.

## Assurance boundary

Producer replay, exact rational checks, same-producer implementation diversity,
mutation controls and a clean package manifest establish bounded internal
consistency. They do not establish correctness, comprehensive bibliographic priority,
unaffiliated reproduction, formal verification, specialist review or editorial
peer review. See `ASSURANCE.md` for the full vector.
