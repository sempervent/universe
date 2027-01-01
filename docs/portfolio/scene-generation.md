# Scene generation workflow (verified)

This is the repeatable pipeline exercised for the portfolio exhibit and CI drift check.

## Prerequisites

```bash
uv sync
```

## One scene export

```bash
# Deep-sky Scene 001
uv run universe generate scene-001 \
  --seed lyman-alpha-furnace \
  --out data/generated/scene-001

# Starter solar system (tutorial / local sky)
uv run universe generate solar-system \
  --seed local-sky \
  --out data/generated/solar-system
```

Each run writes:

| File | Purpose |
|------|---------|
| `scene.json` | Canonical interchange format (+ `_units` block) |
| `summary.md` | Human-readable counts and notable objects |
| `preview.html` | Self-contained Three.js viewer |

Implementation: `src/universe/export/scene_json.py` → `src/universe/preview/static_html.py`.

## Inspect without a browser

```bash
uv run universe inspect data/generated/scene-001/scene.json
uv run universe summarize data/generated/scene-001/scene.json
```

## Determinism gate

Same seed ⇒ identical `scene.json` bytes:

```bash
uv run pytest tests/test_scene_export.py tests/test_region_generation.py -q
```

## Portfolio exhibit sync

Committed copies under `docs/exhibit/` must match generator output:

```bash
uv run python scripts/build_portfolio_exhibit.py --check
```

## HTML demo (game shell, optional)

Separate from the science preview — exports a playable telescope console:

```bash
uv run universe generate solar-system --seed local-sky --out data/generated/solar-system
uv run universe game init --name "Portfolio Smoke" --entity-type backyard_observatory \
  --out data/generated/game-state.json
uv run universe game export-ui \
  --scene data/generated/solar-system/scene.json \
  --out data/generated/telescope-ui.html
open data/generated/telescope-ui.html
```

Requires local file access; not shipped as the default GitHub Pages exhibit.