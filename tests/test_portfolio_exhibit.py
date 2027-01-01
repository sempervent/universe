"""Portfolio Pages exhibit guards."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXHIBIT = ROOT / "docs" / "exhibit"


def test_exhibit_files_present() -> None:
    for slug in ("solar-system", "lyman-alpha-furnace"):
        d = EXHIBIT / slug
        for name in ("scene.json", "summary.md", "preview.html", "MANIFEST.txt"):
            assert (d / name).is_file(), f"missing {d / name}"


def test_exhibit_matches_generator() -> None:
    proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "build_portfolio_exhibit.py"), "--check"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr or proc.stdout