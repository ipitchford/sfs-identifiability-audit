# Suggested claim-ledger additions

## Proved here

**Folded finite-functional identification.** Under the same broad positive-history, fixed-scale, finite-horizon and known-tail assumptions as the unfolded theorem, a linear historical functional with an essentially bounded weight is point-identified by the exact finite-`n` expected folded SFS if and only if its weight lies in the span of the even-lineage kernels

`exp[-C(2j,2) tau]`, `j=1,...,floor(n/2)`.

Boundary: single-population neutral Kingman/infinite-sites setting; exact expected folded spectrum; absolute scale fixed.

## Proved here

**Exact information loss under folding.** Folding retains exactly `floor(n/2)` independent coalescence moments, `c_2,c_4,...,c_{2 floor(n/2)}`, and loses the odd moments. Samples of `2r` and `2r+1` haplotypes therefore have the same exact folded estimand space.

Boundary: same as above; this is structural rank, not a conditioning or finite-data claim.

## Proved here

**Folded-only analytic null family.** For every finite sample size, a rational-Laplace construction gives distinct positive histories with the same exact folded SFS but different exact unfolded SFSs.

Boundary: global analytic null pair; the finite-horizon/common-known-tail non-identification claim follows separately from the projection proof.

## Proposed machinery extension

Fold the direct operator and fixed tail as `G_fold = ZG` and `tail_fold = Z tail`; transform covariance as `Sigma_fold = Z Sigma Z^T`. Existing rank reduction, identified-set linear programmes, dual certificates and resolution-kernel calculations then apply to the folded observation model.

Boundary: an empirical audit still requires a declared folded likelihood/covariance, treatment of missing bins, linkage and any ancestral-state error process.
