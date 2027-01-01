#!/usr/bin/env python3
"""Regenerate static GitHub Pages exhibit artifacts under docs/exhibit/.

The portfolio site serves these self-contained Three.js previews from the
/project-site prefix (https://sempervent.github.io/universe/). No backend required.
"""

from __future__ import annotations

import argparse
import filecmp
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXHIBIT_ROOT = ROOT / "docs" / "exhibit"

# slug, CLI scene kind, generation seed
EXHIBITS: list[tuple[str, str, str]] = [
    ("solar-system", "solar-system", "local-sky"),
    ("lyman-alpha-furnace", "scene-001", "lyman-alpha-furnace"),
]


def _run_generate(kind: str, seed: str, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    cmd = [
        "uv",
        "run",
        "universe",
        "generate",
        kind,
        "--seed",
        seed,
        "--out",
        str(out_dir),
    ]
    subprocess.run(cmd, cwd=ROOT, check=True)


def build_exhibit() -> None:
    for slug, kind, seed in EXHIBITS:
        target = EXHIBIT_ROOT / slug
        if target.exists():
            shutil.rmtree(target)
        target.mkdir(parents=True)
        _run_generate(kind, seed, target)
        manifest = target / "MANIFEST.txt"
        manifest.write_text(
            "\n".join(
                [
                    f"slug: {slug}",
                    f"generator: universe generate {kind}",
                    f"seed: {seed}",
                    "artifacts: scene.json, summary.md, preview.html",
                    "preview: self-contained Three.js (jsDelivr CDN); no server API",
                ]
            )
            + "\n",
            encoding="utf-8",
        )
    print(f"Wrote exhibit artifacts under {EXHIBIT_ROOT}")


def check_exhibit() -> bool:
    ok = True
    with tempfile.TemporaryDirectory(prefix="universe-exhibit-") as tmp:
        tmp_root = Path(tmp)
        for slug, kind, seed in EXHIBITS:
            fresh = tmp_root / slug
            _run_generate(kind, seed, fresh)
            committed = EXHIBIT_ROOT / slug
            for name in ("scene.json", "summary.md", "preview.html"):
                a, b = fresh / name, committed / name
                if not b.is_file():
                    print(f"::error::Missing committed exhibit file {b}", file=sys.stderr)
                    ok = False
                    continue
                if not filecmp.cmp(a, b, shallow=False):
                    print(
                        f"::error::Exhibit drift in {slug}/{name}; "
                        "run: uv run python scripts/build_portfolio_exhibit.py",
                        file=sys.stderr,
                    )
                    ok = False
    if ok:
        print("Portfolio exhibit artifacts match generator output.")
    return ok


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail if docs/exhibit/ does not match a fresh generation",
    )
    args = parser.parse_args()
    if args.check:
        return 0 if check_exhibit() else 1
    build_exhibit()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())