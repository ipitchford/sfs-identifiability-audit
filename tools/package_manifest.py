#!/usr/bin/env python3
"""Write or verify the package inventory without circular hashes."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_PARTS = {".git", ".venv", ".cache", ".pytest_cache", "__pycache__", "build", "dist", "release"}
SKIP_SUFFIXES = {".aux", ".bbl", ".blg", ".fdb_latexmk", ".fls", ".log", ".out", ".pyc"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def package_files(*, include_manifest: bool = False) -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or any(part in SKIP_PARTS or part.endswith(".egg-info") for part in path.parts):
            continue
        if path.suffix in SKIP_SUFFIXES:
            continue
        relative = path.relative_to(ROOT)
        if relative == Path("SHA256SUMS"):
            continue
        if not include_manifest and relative == Path("manifest.json"):
            continue
        files.append(path)
    return sorted(files, key=lambda item: item.relative_to(ROOT).as_posix())


def expected_manifest() -> dict[str, object]:
    records = [
        {
            "bytes": path.stat().st_size,
            "path": path.relative_to(ROOT).as_posix(),
            "sha256": sha256(path),
        }
        for path in package_files()
    ]
    return {
        "file_count": len(records),
        "files": records,
        "package": "sfs-identifiability-audit",
        "version": "0.3.1-review-candidate",
    }


def sums_text() -> str:
    return "".join(
        f"{sha256(path)}  ./{path.relative_to(ROOT).as_posix()}\n"
        for path in package_files(include_manifest=True)
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="rewrite manifest.json and SHA256SUMS")
    args = parser.parse_args()
    expected = expected_manifest()
    expected_json = json.dumps(expected, indent=2, sort_keys=True) + "\n"
    if args.write:
        (ROOT / "manifest.json").write_text(expected_json, encoding="utf-8")
        (ROOT / "SHA256SUMS").write_text(sums_text(), encoding="utf-8")
        print(f"wrote manifest for {expected['file_count']} files")
        return
    actual_json = (ROOT / "manifest.json").read_text(encoding="utf-8")
    if actual_json != expected_json:
        raise SystemExit("manifest.json does not match the package inventory")
    actual_sums = (ROOT / "SHA256SUMS").read_text(encoding="utf-8")
    if actual_sums != sums_text():
        raise SystemExit("SHA256SUMS does not match the package inventory")
    print(f"verified manifest for {expected['file_count']} files")


if __name__ == "__main__":
    main()
