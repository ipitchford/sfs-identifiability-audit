# Producer replay receipt for version 0.2.1

Recorded: 12 August 2026

The version 0.2.0 public package at commit
`fbccb08a37a3557a46222f4ac27e91466cba93fe` was first replayed in a fresh
Python 3.14 environment. Its generated numerical outputs reproduced and its 23
tests passed. Version 0.2.1 then changed assurance terminology, provenance,
status records and the manuscript correction notice; it did not change the
mathematical implementation or declared numerical inputs.

The corrected candidate passed:

```text
python examples/run_all.py
PYTHONPATH=src python -m pytest -q                 # 23 passed
PYTHONPATH=src python -O examples/run_all.py
python -O tools/check_receipt.py                  # explicit conditions passed
python tools/package_manifest.py                  # complete inventory verified
```

The optimized route is not described as an optimized pytest run: ordinary
pytest assertions are removed by `python -O`. Instead, the producer pipeline is
rerun under optimization and its result is checked by explicit exception-based
conditions. The mutation-control subprocess runs the ordinary test mode and
reports nine passing controls.

This receipt establishes producer-side replay and package integrity only. It
does not establish independent reproduction, independent reimplementation,
formal verification, specialist review, editorial peer review, novelty,
priority, or biological truth.
