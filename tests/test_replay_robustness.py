"""Regression checks for deterministic subprocess replay."""

from __future__ import annotations

from pathlib import Path

from examples.run_all import run_pytest_suite


def test_structured_pytest_count_ignores_force_color(tmp_path: Path) -> None:
    test_file = tmp_path / "test_probe.py"
    test_file.write_text(
        "def test_probe():\n"
        "    assert 2 + 2 == 4\n",
        encoding="utf-8",
    )

    count = run_pytest_suite(
        [test_file],
        inherited_env={"FORCE_COLOR": "1"},
    )

    assert count == 1
