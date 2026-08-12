# Claim-to-evidence index

| Claim or status statement | Primary evidence | Boundary |
|---|---|---|
| Finite-SFS linear-functional characterisation | `manuscript/sfs_identifiability_audit.tex`, theorem and proof | Written candidate proof; not formally verified or specialist-reviewed. |
| Explicit positive null family | Manuscript construction; `src/sfs_identifiability/null_pairs.py`; mutation controls | Exact construction plus producer checks; semantic correctness remains separately reviewable. |
| Certified complexity-indexed bounds | `src/sfs_identifiability/bounds.py`; `results/complexity_sensitivity.csv`; verification receipt | Sharp only for each declared finite grid/class; certificates check encoded programs. |
| Same-producer bridge cross-validation | `src/sfs_identifiability/independent_forward.py`; bridge and mutation tests | Distinct formulation and code path, but not unaffiliated reproduction or reimplementation. |
| Stage-two audit findings | Zenodo records `10.5281/zenodo.21893667` and `10.5281/zenodo.21893989` | Conditional on data-informed error-model settings and deposited spectra. |
| Review status | `PROVENANCE.md`; `results/producer_self_review.md` | Producer review only; unarchived model critiques are not counted as external review. |
| Correction history | `CORRECTIONS.md` | Version 0.2.0 remains public; version 0.2.1 supersedes its terminology and provenance metadata. |
