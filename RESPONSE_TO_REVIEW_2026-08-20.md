# Response to the 20 August 2026 full review

**Decision:** the release hold was accepted. All seven must-fix items and all
eleven minor comments were addressed in version `0.3.2-candidate`.

## Must-fix dispositions

1. **Calendar composition and endpoint — accepted.** Lemma 2 now proves
   uniform convergence and uniform bi-Lipschitz control of the inverse maps,
   uses continuous approximation plus a change-of-variables bound to establish
   `L1` composition convergence, and covers `0 <= a < b < cT`. Theorem 4 now
   uses the same endpoint convention as the exact example.
2. **Folded function space — accepted.** Theorem 5 now assumes
   `w in L-infinity[0,T]`; the proof explicitly derives boundedness of the
   projection residual. `CLAIMS.json`, the folded documents, executive summary
   and page copy use the same boundary.
3. **Joint and inherited claims — accepted by removal.** The unreconstructible
   joint numerical example, figure, result object and headline metrics were
   removed. The unsupported folded-Yoruba row was removed. The current claim
   ledger was rebuilt around this manuscript; predecessor numerical outputs not
   used by the theorem package were removed. Git history retains them.
4. **Colour-sensitive replay — accepted.** Pytest now runs with colour and
   third-party plugin autoload disabled, and pass counts come from JUnit XML
   rather than terminal prose. A `FORCE_COLOR=1` regression test exercises the
   structured runner. The receipt records the interpreter, platform,
   dependency-lock hash and subprocess settings.
5. **Population-genetic bridge — accepted.** Proposition 1 now cites Bhaskar
   and Song equation (4), Lemma 1 and proof equations (7)–(8), with Lemma 13 for
   folding. It separately defines expected branch lengths, expected mutation
   counts and normalised composition, including the scale boundary.
6. **Claim scope — accepted.** A claim-scope matrix separates proved sharp
   means/ratios, specified complete-law corollaries, first-order joint/linkage
   statements, separate event attributes and the absent empirical verdict.
7. **Human-event rhetoric — accepted.** “Must be settled by” was replaced with
   a necessary matched-comparison design that also recognises linked, ancient-
   DNA, fossil and other external evidence.

## Further strengthening

- The exact example and figure captions state that the windows are
  dimensionless and are not the 813–930 ka interval.
- “Physical” and “ordinary” time were standardised to calendar time where they
  refer to the interpreted target.
- “Proved here” became “proved in this candidate”.
- The stale `DEFINITIVE_THESIS.md` code locator now points to the current
  manuscript and `CLAIMS.json`.
- The manuscript bibliography heading is now “References”.
- The 1,280-individual statement is explicitly an effective breeding-
  population estimate under the fitted model, not a census count.
- The supplied review is preserved byte-for-byte at
  `reviews/REVIEW_2026-08-20.md` with SHA-256
  `3c76c5ac07c6855b7fee51466f94540d45ad00b3bbcb2d04323743a93beaba30`.

## Remaining assurance limits

The reviewer’s favourable theorem audit is third-party review material, but no
verified reviewer identity or specialist credential accompanies it. It is not
represented as editorial peer review or verified specialist review. A broader
priority search, unaffiliated archive rerun, independent implementation and
formal verification remain absent.
