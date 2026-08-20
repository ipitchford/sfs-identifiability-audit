# Producer replay receipt for version 0.3.2-candidate

**Date:** 20 August 2026
**Environment:** macOS arm64; Python 3.14.6; dependencies pinned by
`requirements.lock`.

## Passed gates

1. `PYTHONPATH=src .venv/bin/python3 -m pytest -q --color=no` — **120 passed**.
2. `PYTHONPATH=src .venv/bin/python3 examples/run_all.py` — regenerated the
   theorem-relevant verification receipt, calendar collision, folded rank audit,
   tables and figures, including a `FORCE_COLOR=1` subprocess regression.
3. `PYTHONPATH=src .venv/bin/python3 -O examples/run_all.py` — passed with
   exception-based semantic gates active.
4. `.venv/bin/python3 -O tools/check_receipt.py` — passed explicit status,
   creator, assurance, collision, folded-rank and numeric-drift checks.
5. The mutation subprocess disables colour and third-party pytest plugin
   autoload, records its count from JUnit XML and passes under inherited
   `FORCE_COLOR=1`. Eleven hostile controls plus one clean comparison pass;
   three hostile calendar mutations are included.
6. Folded parity and exact-rank audit passed for every sample size 2 through 30;
   the exact five-haplotype folded null direction passed.
7. The same-producer generator and Tavaré routes agreed within
   (3.34\times10^{-16}) on the declared nonconstant checks.
8. Exact analytic calendar collision retained Laplace zeros at rates 1 and 3,
   positivity bounds (h_-\ge1/5), (h_+\ge29/45), and ratios
   0.4411819836014268 and 1.7935760643621103.
9. The Anonymous PDF was rebuilt from Markdown and visually inspected at the
   title, theorem and references pages. PDF metadata reports
   `Author: Anonymous` and contains no personal-channel video reference.

## Assurance boundary

The machine receipt records the exact interpreter path, platform, dependency-
lock SHA-256 and subprocess configuration. This is producer replay of supplied and integrated code, not unaffiliated
reproduction, independent reimplementation, formal verification, specialist
review or editorial peer review. Unreconstructible predecessor joint metrics
are excluded from the final candidate.
