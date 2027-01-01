# universe

`universe` is an **engine-agnostic cosmic visualization sandbox**: deterministic Python generators emit JSON scene data, browser previews render that data with Three.js, and a separate **telescope-discovery game prototype** (CLI, static HTML, Godot) wraps the same data.

This project site (`https://sempervent.github.io/universe/`) is prepared on branch `docs-portfolio-wave2-2027`. **Pages deploy is intentionally disabled** until the repository owner enables GitHub Actions publishing (see [GitHub Pages](portfolio/deployment.md)).

## What is scientifically modeled

- Comoving coordinates, documented unit conventions, and honest simplifications ([Science model](science-model.md)).
- Procedural placement rules inspired by astrophysics, **not** N-body or hydrodynamic simulation.
- Scene metadata lists **scientific caveats** per export.

## What is game fiction

- Twelve-tier telescope progression including **speculative** instruments (“now-scope” and similar).
- Research points, surveys, milestones, and entity naming — mechanics for playtesting, not observatory operations.
- Visual modes (beauty, x-ray, radio, …) emphasize readability over flux-calibrated rendering.

## Try the static browser exhibit (no backend)

Self-contained previews load Three.js from jsDelivr and embed scene JSON inline:

| Exhibit | Description | Open |
|---------|-------------|------|
| Starter solar system | Sun, Moon, planets — local tutorial scene | [3D preview](exhibit/solar-system/preview.html) |
| Scene 001 | “The Lyman-alpha Furnace” (z ≈ 3.1 protocluster) | [3D preview](exhibit/lyman-alpha-furnace/preview.html) |

Paths are relative so they resolve under the `/universe/` project prefix when hosted on GitHub Pages.

## Reproduce locally

```bash
uv sync
uv run universe generate solar-system --seed local-sky --out data/generated/solar-system
open data/generated/solar-system/preview.html

# Regenerate committed Pages exhibit (maintainers)
uv run python scripts/build_portfolio_exhibit.py
uv run python scripts/build_portfolio_exhibit.py --check
```

## Parent portfolio

[sempervent.github.io](https://sempervent.github.io/) · [Projects — Universe](https://sempervent.github.io/projects/#universe)