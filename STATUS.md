# Publication status

Version 0.2.1 is an **unrefereed, producer-replayed candidate**. It is a
terminology, provenance and communication correction to version 0.2.0; the
theorem, numerical examples and certified endpoints are unchanged.

- Public availability: expected through the immutable `v0.2.1-candidate`
  GitHub release and Zenodo version DOI `10.5281/zenodo.21907269`.
- Producer-side replay: passed in a fresh environment, including 23 normal-mode
  tests, mutation controls, an optimized (`python -O`) pipeline replay, an
  explicit receipt checker and manifest verification.
- Independent rerun: not assessed; no unaffiliated party has published a rerun.
- Independent reimplementation: not assessed. The Tavaré-formula route is a
  distinct implementation produced within the same coordinated workflow.
- Formal verification: not assessed.
- Specialist review: not assessed.
- Editorial peer review: not assessed.
- Environment reproducibility: partial; dependencies are pinned and CI covers
  declared Python versions, while floating-point receipts may vary in final
  units across platforms.

See `ASSURANCE.md`, `PROVENANCE.md` and `CORRECTIONS.md` for the exact boundary.
