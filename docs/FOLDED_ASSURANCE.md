# Assurance note

## Corpus boundary

Initially inspected on 17 August 2026 and extended on 20 August 2026:

1. Evidence Press release and version 0.2.1 manuscript/repository.
2. The exact coalescence-to-unfolded-SFS matrix in `independent_forward.py`.
3. The direct generator-based forward operator in `operators.py`.
4. Bhaskar and Song (2014), especially the folded-SFS proof and coefficient-parity lemma.

A formula-first, target-specific search was used to look for an existing
if-and-only-if folded *functional* characterisation. No exact statement was
located, but Bhaskar and Song's finite Laplace coordinates and folded parity are
direct prior art for its essential ingredients. This was not a systematic
bibliographic review; see `PRIORITY_SEARCH.md` for queries and dispositions.

## Inspected and derived claims

| Claim | Basis | Status |
|---|---|---|
| The unfolded transform `gamma = W c` is invertible. | Current theorem package and Bhaskar–Song Lemma 1. | Prior result used as an assumption. |
| `W[n-b,m] = (-1)^m W[b,m]`. | Bhaskar–Song Lemma 13; exact rational replay in tests. | Prior result, replayed. |
| Folding annihilates all odd `c_m` columns. | Immediate algebra from the parity identity. | Proved and exactly tested. |
| The even folded block is invertible. | `rank(ZW)=rank(Z)=floor(n/2)` and only even columns remain. | Proved; exact determinants checked for `2 <= n <= 30`. |
| Identified folded linear weights are exactly the span of the even kernels. | Projection argument under the current theorem's positivity/neighbourhood/tail assumptions. | Proved in this overlay. |
| `n=2r` and `n=2r+1` have the same folded functional space. | Equality of their retained even lineage sets. | Corollary, exact. |
| A finite-exponential direction can change the unfolded SFS while leaving the folded SFS exactly fixed. | Rational-Laplace construction; exact `n=5` example. | Proved and exactly tested. |

## Design assumptions

The theorem retains the current paper's model and function-class boundary:

- one panmictic population;
- neutral Kingman coalescent;
- infinite-sites mutation bridge;
- transformed coalescent time;
- exact expected spectrum;
- fixed absolute scale for absolute linear functionals;
- finite horizon with a common known tail for the if-and-only-if theorem;
- an admissible class containing an `L-infinity` neighbourhood of a positive history.

It does not cover population structure, selection, recurrent mutation, uncertain folding/mispolarisation, linked-locus dependence, discrete generations or joint spectra.

## Controls run

- The final integrated package passes 120 deterministic tests; folded-specific
  parity, rank and null controls are included in that total.
- Exact coefficient parity checked for every `2 <= n <= 20`.
- Exact zero odd columns and nonzero even-block determinants checked for every `2 <= n <= 30`.
- Fold-then-forward and forward-then-fold operators agreed exactly at floating representation for a grid example.
- Even/odd sample-size plateau checked for `r=1,...,14`.
- The `n=5` null direction produced exact moment change `(0,-1/20,0,3/143)`, exact nonzero unfolded change `(-57,-29,29,57)/572`, and exact zero folded change.
- Global positivity of `h_plus/minus = 1 plus/minus 0.01 g` follows from the conservative bound `|g| <= 49`, giving `h_plus/minus >= 0.51`.

## Missing assurance

- no population-genetics specialist proof review;
- no unaffiliated rerun or independent reimplementation;
- no formal proof;
- no systematic bibliographic priority review (a bounded formula-first audit is supplied);
- no empirical folded-data audit;
- no covariance-aware or mispolarisation-aware real-data implementation;
- no numerical conditioning study of the folded even block beyond exact nonsingularity.

## Bounded conclusion

The algebraic extension is complete under the stated model: exact folding changes the finite identified functional space from all lineage kernels `m=2,...,n` to the even lineage kernels `m=2,4,...,2 floor(n/2)`. This establishes structural identification, not stable estimation from finite genomic data.
