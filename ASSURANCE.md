# Assurance boundary

| Dimension | State | Evidence and limit |
|---|---|---|
| Availability | Passed after public readback | GitHub and Zenodo make exact versioned bytes retrievable; availability does not establish correctness. |
| Internal replay | Passed | The producing workflow ran 23 normal-mode tests and mutation controls, then reran the producer pipeline under optimized Python and checked its receipt with explicit fail-closed conditions. |
| Independent rerun | Not assessed | No public unaffiliated rerun has been identified. |
| Independent reimplementation | Not assessed | The Tavaré-formula route shares no code with the primary operator, but both were produced in the same coordinated workflow. This is implementation diversity inside producer replay. |
| Formal verification | Not assessed | No theorem or checker is formalised in a proof assistant. |
| Specialist review | Not assessed | No public population-genetics or inverse-problems specialist review is linked. |
| Editorial peer review | Not assessed | No journal or venue has conducted review to a decision. |
| Environment reproducibility | Partial | Dependencies and commands are pinned; final floating-point units may vary by platform and BLAS. |

The checks support only the encoded formulas and declared package invariants.
They do not establish that the model represents population history correctly,
that the contribution is novel, or that the applied audit settles the disputed
bottleneck.

The stage-two applied audit is separately archived. Its error-model form and
parameter ladders were selected using stage-one rejection diagnostics from the
same nine spectra. No real-data certified interval endpoint had been computed
before the A2 freeze. That ordering is transparent data-informed protocol
development, not a claim that every analysis choice was frozen before data
contact.
