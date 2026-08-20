# Citation and priority audit

**Search and verification date:** 20 August 2026
**Scope:** population-genetic operator bridge, calendar/genetic-time mapping,
finite expected-SFS identifiability, sharp target functionals, exact witness,
folding and adjacent inferential-limit literature.
**Decision:** citations support the operator bridge. Several ingredients collide
with prior work. The assembled sharp-window statement is a target-specific
formalisation with bounded, unresolved priority—not a claimed first theorem.

The complete formula-first record is in `PRIORITY_SEARCH.md`; its frozen object
definition is `PRIORITY_TARGET.yaml`.

## Exact primary-source inspection

The following author-hosted primary PDFs were inspected locally. Their bytes
are not redistributed; hashes make the inspection boundary reproducible.

| Source | SHA-256 | Load-bearing finding |
|---|---|---|
| Myers, Fefferman & Patterson (2008) | `0466bac14dd59adc36971a3d01249ef2b688158e11285f8d78d82f7fa680050d` | Calendar/genetic-time distinction, inverse integral map, same-spectrum calendar histories, invisible bottleneck and exponential projections. |
| Bhaskar & Song (2014) | `e91c6f93ab4226140b7565e0a816e514cc4e4b5491e8b892f314933e1908e89f` | Finite Laplace coordinates, invertible SFS bridge up to scale, scale equivalence and folded parity. |
| Kim, Mossel, Rácz & Ross (2015; arXiv v2) | `bc42ffabeb9033f96e490a623e6b5458e864b2cd5528f8ce6fcb730afb382442` | Exact-coalescence-data recovery bounds; a richer observation than a finite expected SFS. |
| Johndrow & Palacios (2019; author manuscript) | `aeb48f94704fb8992b2ae5297e9354e6c5328ce6f71a194f7fb89a640cf11ab1` | Exact hypothesis-testing limits for coalescent-time observations and design. |

Terhorst–Song and Rosen et al. were inspected through their primary PMC/OUP
full-text records. Baharian–Gravel was verified through the publisher/PubMed
record and its preprint identity. Searches never treat snippets as proof of an
unstated theorem.

## Corrected operator locators

Bhaskar and Song (2014) support the manuscript as follows:

- equation (4): `E[T_m,m]` is a Laplace transform of the time-rescaled history;
- Lemma 1 and proof equations (7)–(8): expected branch lengths map invertibly
  through lineage-state times to `c_2,...,c_n`, up to common scale;
- Lemma 10: common rescaling of the coordinates corresponds to the stated
  population-size/time scaling; and
- Lemma 13 and the folded section: the reversal parity used by the folded
  proposition.

The manuscript separately defines expected branch length, mutation-count
expectation, normalised composition and absolute scale.

## Material priority correction

Myers et al. (2008) are closer than the earlier audit recorded. Their equations
(7), (11) and (12) distinguish calendar and genetic time and give the inverse
integral mapping. Their Section 5 constructs positive alternative histories in
calendar time with the same allelic spectrum; their discussion explicitly
describes an invisible bottleneck and interprets recoverable information as
projections on exponential kernels.

Accordingly, this release does **not** claim originality for:

- demographic non-identifiability from an allelic spectrum;
- the calendar/genetic-time mechanism;
- invisible bottlenecks or expansions;
- the exponential-projection interpretation;
- finite Laplace coordinates, restricted-family identifiability or folding
  parity; or
- general fibre, constant-rank or Gaussian data-processing results.

The publishable contribution is narrower: a formal sharp calendar-window mean
and ratio, its derivative through the inverse time map, a finite expected-SFS
non-factorisation theorem over the declared positive class, an elementary
positive `n=3` exact witness, and a target-specific evidence/design synthesis.

## Concentric search and citation closure

The search covered:

1. originating sources, cited sources and citation neighbours of Myers,
   Bhaskar–Song and Rosen et al.;
2. exact coefficient and rational-transform fingerprints for the `n=3` witness;
3. calendar/genetic/diffusion/coalescent-time aliases;
4. finite Laplace samples, exponential moment annihilation, inverse problems,
   adjoint ranges and moment problems;
5. target identification, partial identification and semiparametric tangent
   information terminology; and
6. OpenAlex, Crossref, PubMed, primary publisher/full-text pages and broad web
   full-text search.

The Bhaskar-citing OpenAlex query for `window mean calendar time` returned no
works. Formula searches for `(4,-15,12)` and
`(s-1)(s-3)/((s+1)(s+2)(s+3))` found no population-genetic match. These are
negative search observations only.

## Positioning against adjacent work

- Terhorst & Song (2015) establish finite-data minimax limits, not equality of
  oracle expected summaries.
- Kim et al. (2015) and Johndrow & Palacios (2019) study recovery or testing
  from exact coalescent times, a richer observation.
- Rosen et al. (2018) characterise the geometry of achievable expected spectra
  and finite-epoch recapitulation.
- Baharian & Gravel (2018) construct highly similar finite-genome distributions
  under reasonable histories.
- Waltoft & Hobolth (2018) and DeWitt et al. (2021) develop non-parametric
  estimators; they are not target-identification theorems.

## Permitted and forbidden language

Permitted: “target-specific formalisation”, “explicit construction in this
candidate”, and “the same statement was not found in the bounded search
described here”.

Forbidden: “first”, “novel theorem”, “priority established”, “new demographic
non-identifiability mechanism”, or any suggestion that a failed search proves
historical absence.

## Residual limits

This is a reproducible, formula-first targeted audit, not a registered
systematic review. It lacks complete Scopus, Web of Science and MathSciNet
closure, multilingual grey-literature coverage and author enquiries. The
priority outcome therefore remains `BRIDGE / BOUNDED UNCERTAINTY`.
