# Producer self-review of v0.1.0

**Version 0.2.1 provenance correction.** The core review below is retained as
a historical producer-side record. Version 0.2.0 described later repair inputs
as external reviews, but no public review texts, stable identifiers, reviewer
identities or conflict statements were deposited. They are therefore treated
in version 0.2.1 as unarchived model critiques, not external specialist review,
editorial peer review or independent reproduction.

**Provenance.** This document was written by the producing workflow after
the analyses were complete. It is a producer-side self-review, not an
external or independent review, and its conclusions (including any
statement that a theorem "is valid") are producer conclusions that have
not received external specialist review. The v0.2.0 repairs responding to the
unarchived model critiques are documented in the README, manuscript and
verification receipt; version 0.2.1 corrects their assurance classification.

## Review question

Does the package establish a defensible replacement for unrestricted
site-frequency-spectrum demographic reconstruction, and do its computations
support its claims?

## Findings

### 1. Mathematical core

The finite-SFS functional theorem is valid under its stated conditions. The
proof uses the orthogonal complement of the finite exponential-kernel span.
The common known tail and fixed absolute scale are necessary qualifications;
the manuscript states both. The result applies to linear functionals of the
history in transformed coalescent time, not directly to point values or
ordinary-time event parameters.

The rational-Laplace construction is algebraically correct. Its transform has
zeros at all observed coalescent rates. Scaling the inverse transform and
adding or subtracting it from a unit baseline produces positive valid
histories. The numerical residual is a check on implementation, while exact
zero follows from the rational numerator.

No contradiction with Bhaskar--Song restricted-family identifiability arises:
the null perturbation reaches the maximum sign-change complexity available to
an `n`-term exponential sum.

### 2. Numerical verification

Six deterministic tests pass. The constant-history identity is recovered to
machine precision. A second forward implementation based on an adaptive ODE
solver and Gauss--Legendre quadrature agrees with the matrix-exponential
operator to about `1e-15`. The linear-program extrema satisfy the moment
equalities to about `1e-10`, consistent with the linear-program solver's
feasibility tolerances.

The Kullback--Leibler calculation is conditional on segregating sites and on
site independence. It should be read as an optimistic information benchmark,
not a genome-length forecast. The manuscript says this explicitly.

### 3. Literature and live application

The literature synthesis represents both sides of the current 900 kya human
bottleneck dispute. It does not infer that general non-identifiability proves
the event false, and it does not treat fossil chronological consistency as
proof of SFS identification.

### 4. Remaining blockers

- Bibliographic priority for the functional theorem and rational null family
  has not been established by a specialist novelty search.
- The sharp bounds are grid- and class-conditional. A production application
  needs convergence checks across grids and a covariance confidence set rather
  than exact moment equality.
- Real data require a folded or unfolded SFS error model, genomic-block
  covariance, mutation-rate uncertainty, ancestral-state uncertainty,
  selection and structure analyses.
- The current examples cover a single panmictic population. Joint SFS and
  structured-coalescent extensions remain to be proved.
- Resolution kernels use an illustrative identity penalty. A real audit must
  insert the empirical covariance matrix.

## Verdict

The package completes the conceptual and computational research programme at
proof-of-principle standard. It supports a strong methodological conclusion
and supplies reproducible tools. It is not yet an empirical reanalysis of a
specific population, and it should not claim bibliographic novelty or final
adjudication of the human bottleneck dispute without specialist review and a
frozen real-data audit.
