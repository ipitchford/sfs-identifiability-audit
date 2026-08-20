# Formula-first priority report: sharp calendar targets from a finite expected SFS

**Search date:** 20 August 2026  
**Corpus boundary:** primary full texts or publisher records; OpenAlex citation
graph; Crossref/PubMed metadata; broad web formula and phrase searches.  
**Decision:** `BRIDGE / BOUNDED UNCERTAINTY` for the assembled sharp-window
statement; established collisions for several ingredients.

## Frozen contribution units

1. The finite expected-SFS observation is a finite set of Laplace coordinates.
2. Calendar time is the inverse integral of the time-rescaled history.
3. A sharp calendar-window mean has a discontinuous derivative weight at a
   constant history and therefore lies outside the finite continuous-kernel span.
4. The explicit `n=3` function
   `4 exp(-tau) - 15 exp(-2 tau) + 12 exp(-3 tau)` annihilates the lineage rates
   1 and 3 and yields positive histories with ratios 0.441 and 1.794.

The search did not count general fibre factorisation, constant-rank calculus,
Gaussian constrained information or linear data processing as new.

## Normalisation and object fingerprints

| Object | Canonical fingerprint | Translations searched |
|---|---|---|
| Finite observation | `Lh(binomial(m,2))`, `m=2,...,n` | expected SFS, first-coalescence times, exponential moments |
| Calendar map | `u_h(tau)=integral_0^tau h(s) ds` and its inverse | genetic time, diffusion time, coalescent time, cumulative hazard |
| Target derivative | normalised indicator of `[a/c,b/c]` | sharp window, interval mean, event severity, bounded functional |
| `n=3` witness | coefficients `(4,-15,12)` | rational exponential sum, moment annihilator |
| Witness transform | `(s-1)(s-3)/((s+1)(s+2)(s+3))` | exact formula, numerator/denominator and partial fractions |

## Decisive collisions and bridges

### Myers, Fefferman and Patterson (2008): ingredient collision

The primary full text explicitly distinguishes calendar time from genetic time,
defines the inverse integral map, constructs calendar-time histories with the
same allelic spectrum, describes an invisible bottleneck, and says that the
spectrum measures projections onto exponential basis functions. This collides
with any claim that the coordinate mechanism, invisible-history idea or
exponential-projection interpretation originates here.

It does not state the present sharp-window mean/ratio theorem or the finite
`n=3` rational witness. The present relationship is therefore a target-specific
formalisation and finite-sample bridge, not a replacement for that paper.

### Bhaskar and Song (2014): finite-coordinate collision

Equation (4) gives the finite Laplace coordinates. Lemma 1 and its proof give
the invertible SFS-to-coalescence route up to scale; Lemma 10 identifies the
scale equivalence; the folded section supplies the parity result. These are
prior results and are labelled that way in the claim ladder.

### Terhorst and Song (2015), Kim et al. (2014), Johndrow and Palacios (2019)

These works study finite-data or genealogy-level distinguishability and design.
They are adjacent but do not collide with exact equality of a finite expected
SFS or with the sharp-target fibre statement.

### Rosen et al. (2018) and Baharian–Gravel (2018)

Rosen et al. characterise the geometry of achievable finite expected spectra
and finite-epoch recapitulation. Baharian and Gravel construct near-equivalent
reasonable histories at finite genome length. Neither inspected record states
the current target-specific sharp-window theorem.

## Search log

| Corpus | Query family | Result |
|---|---|---|
| Primary full text | Myers paper: `calendar`, `Laplace transform`, `population history`, projection language | Decisive ingredient collision found. |
| Primary full text | Bhaskar–Song equations (2)–(4), Lemma 1, Lemma 10, folded section | Finite-coordinate, scale and folding collisions confirmed. |
| Primary/publisher records | Terhorst–Song; Rosen et al.; Baharian–Gravel; Kim et al.; Johndrow–Palacios | Adjacent limits and geometry, no sharp-window statement located. |
| OpenAlex citation graph | works citing Myers/Bhaskar/Rosen plus `calendar time`, `target functional`, `window mean`, `functional identifiability` | No same statement located; zero result for Bhaskar-citing `window mean calendar time`. |
| Formula search | coefficient tuple `(4,-15,12)` and full rational Laplace transform | No population-genetic collision located. |
| Cross-domain aliases | cumulative hazard, time change, finite Laplace samples, moment annihilator, semiparametric target | Standard ingredients located; no same assembled SFS statement located. |

Raw OpenAlex query responses used for screening are retained in the publication
working record, not redistributed as research content.

## Outcome by contribution unit

| Unit | Outcome | Allowed wording | Forbidden wording |
|---|---|---|---|
| Time-rescaling/calendar mechanism | `COLLISION` | “Following Myers et al. and Bhaskar–Song” | “introduced here” |
| Exponential projection and broad demographic ambiguity | `COLLISION` | “established prior work” | “new non-identifiability principle” |
| Sharp-window target theorem | `BRIDGE / BOUNDED UNCERTAINTY` | “target-specific formalisation; same statement not found in this bounded search” | “first theorem”, “proved novel” |
| Exact positive `n=3` witness | `CLEAR WITHIN RECORDED BOUNDARY` | “explicit construction in this candidate” | “first construction” |
| Verification package | `CLEAR WITHIN RECORDED BOUNDARY` | “producer-side exact replay artifact” | “independent reproduction” |

## Missingness and rerun triggers

The audit is not a registered systematic review and lacks complete Scopus, Web
of Science and MathSciNet closure, multilingual grey-literature coverage and
author enquiries. Priority must be revisited if a source states an interval
target in calendar time, if the theorem is reduced to a named moment-problem
result, or if the `n=3` rational witness is found under another normalisation.
