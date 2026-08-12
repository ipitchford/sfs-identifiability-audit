# Executive summary

## Bounded conclusion

A finite expected site-frequency spectrum does not identify an unrestricted
population-size curve. In coalescent time, a sample of `n` haplotypes supplies
`n-1` Laplace-transform values. Over a broad positive class, those values
point-identify exactly the linear historical functionals whose weights lie in
the span of the corresponding exponential kernels.

A piecewise or smoothness-constrained program can still return a unique curve.
That curve is identified jointly by the spectrum and the imposed family,
change-point count, prior or regularisation penalty.

## What this package adds

1. **Finite-SFS functional theorem.** It characterises the complete linear
   estimand space under a broad class rather than merely restating that the
   inverse curve is non-unique.
2. **Explicit positive null pairs.** A rational Laplace transform constructs
   distinct smooth histories with exactly the same finite-sample expected SFS
   for every finite sample size.
3. **Resolution-kernel reporting.** Any linear estimate is reported as the
   historical average it actually observes, including side-lobes and noise
   amplification.
4. **Complexity-indexed sharp bounds.** Linear programming minimises and
   maximises a historical feature under exact moments, positivity and a
   declared total-variation budget.
5. **Publication audit.** The protocol separates SFS-identified,
   partially identified, class-identified, externally corroborated and
   narrative-only claims.

## Numerical stress tests

- A direct coalescent generator reproduces the constant-history branch SFS
  `2/i` to maximum absolute error `8.88e-16` at `n=30`.
- A separately implemented Tavaré-formula route to the coalescence-to-SFS
  bridge (closed-form ancestral-process coefficients plus exact rational
  block-size fractions, sharing no code with the primary operator) agrees with
  the generator route to `3.3e-16` on non-constant histories. Both routes were
  produced in the same coordinated workflow: this is internal implementation
  diversity, not independent reproduction or reimplementation. The
  moment-to-SFS transform is certified exactly invertible (non-zero rational
  determinant) at `n=15` and `n=30`. Eight mutation and negative controls each
  fail loudly when a load-bearing component is deliberately corrupted.
- For `n=12`, the analytic null pair remains positive, has 11 sign changes and
  has maximum high-precision moment residual `3.04e-96`. Positivity is
  certified globally on `[0, infinity)` by a Bernstein polynomial bound
  (`sup |g| <= 1.00010`, margin `0.1999` at `epsilon = 0.8`).
- For `n=30`, a 90% bottleneck and a genuinely continuous piecewise-linear
  history constrained to remain above 50.4% of baseline have normalised
  expected-SFS total-variation distance `4.70e-8`. Their conditional
  Kullback-Leibler divergence is `2.01e-14` nats per independent segregating
  site; the reciprocal (`~5.0e13` sites) is the number at which the expected
  log-likelihood ratio equals one, not a power calculation.
- With exact `n=15` moments from a constant history, the certified bound on the
  mean over `tau in [0.8,1.2]` for the declared 60-cell grid class widens from
  `[0.953, 1.047]` at total-variation budget `0.5` to `[0.050, 2.104]` at
  budget `200`. Every endpoint carries a high-precision dual certificate; a
  declared grid ladder (30 to 180 cells) reports how the discretised bounds
  grow towards the continuous bounded-variation class. The narrower v0.1.0
  intervals were artefacts of imposing noise-level equality directions and are
  superseded.

## Recommended minimum reporting standard

Every detailed SFS-based demographic claim should include the exact data
object, the model-family ledger, a genomic-block covariance estimate, the
realised temporal resolution kernel, adversarial upper and lower histories,
complexity and processing sensitivity, linked-summary validation, and a
bounded statement of what survives.

## Status correction in version 0.2.1

Version 0.2.1 changes no theorem or numerical result. It names Ian Pitchford as
scholarly creator, records AI-agent work as provenance, classifies the second
bridge route as same-producer implementation diversity, and treats the two
unarchived model critiques reported by v0.2.0 as non-auditable inputs rather
than external review. The associated stage-two audit used a disclosed
data-informed error-model ladder; its certified findings remain conditional on
those settings and on the deposited spectra.
