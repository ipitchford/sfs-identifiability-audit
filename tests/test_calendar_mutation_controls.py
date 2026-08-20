"""Hostile receipt mutations must be rejected by the calendar-collision gate."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
RECEIPT = json.loads(
    (ROOT / "results" / "exact_calendar_collision.json").read_text(encoding="utf-8")
)
CHECKER = ROOT / "tools" / "check_calendar_collision.py"


def _wrong_laplace(record: dict[str, object]) -> None:
    record["exact_laplace_values"]["1"] = "1/60"  # type: ignore[index]


def _wrong_calendar_integral(record: dict[str, object]) -> None:
    record["histories"][0]["calendar_ratio"] = "0.5"  # type: ignore[index]


def _swapped_history_labels(record: dict[str, object]) -> None:
    histories = record["histories"]  # type: ignore[assignment]
    histories[0]["history"], histories[1]["history"] = (  # type: ignore[index]
        histories[1]["history"],
        histories[0]["history"],
    )


@pytest.mark.parametrize(
    "mutate",
    [_wrong_laplace, _wrong_calendar_integral, _swapped_history_labels],
)
def test_calendar_receipt_mutations_fail_closed(tmp_path: Path, mutate) -> None:
    record = copy.deepcopy(RECEIPT)
    mutate(record)
    path = tmp_path / "mutated.json"
    path.write_text(json.dumps(record), encoding="utf-8")
    completed = subprocess.run(
        [sys.executable, str(CHECKER), "--receipt", str(path)],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert completed.returncode != 0
    assert "differs from independent regeneration" in completed.stderr
