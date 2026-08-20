#!/usr/bin/env python3
"""Fail-closed validator for the exact calendar-collision receipt."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GENERATOR = ROOT / "tools" / "verify_exact_calendar_collision.py"
DEFAULT_RECEIPT = ROOT / "results" / "exact_calendar_collision.json"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path, default=DEFAULT_RECEIPT)
    args = parser.parse_args()
    actual = json.loads(args.receipt.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory(prefix="sfs-calendar-check-") as directory:
        regenerated = Path(directory) / "receipt.json"
        subprocess.run(
            [sys.executable, str(GENERATOR), "--output", str(regenerated)],
            cwd=ROOT,
            check=True,
            stdout=subprocess.DEVNULL,
        )
        expected = json.loads(regenerated.read_text(encoding="utf-8"))
    if actual != expected:
        raise SystemExit("calendar collision receipt differs from independent regeneration")
    print("calendar collision receipt: exact regeneration matched")


if __name__ == "__main__":
    main()
