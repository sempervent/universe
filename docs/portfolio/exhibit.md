# Portfolio static exhibit

The public exhibit is **fully static**: HTML + CDN Three.js + inline JSON. There is no API, WebSocket, or server-side rendering on GitHub Pages.

Solar-system `scene.json` stores positions in cMpc (AU × conversion). The browser preview maps those coordinates with the same log-radial AU layout as the Godot scene map so the Sun, planets, and moons are visible. Moon markers may be offset in display space; the JSON distances stay physical.

## Hosted paths (when Pages is enabled)

| URL (under project site) | Artifact |
|--------------------------|----------|
| `/universe/exhibit/solar-system/preview.html` | Starter solar system |
| `/universe/exhibit/lyman-alpha-furnace/preview.html` | Scene 001 deep-sky slice |

MkDocs copies everything under `docs/` into the site output, so `docs/exhibit/**` becomes `/exhibit/**` on the deployed prefix.

## Accessibility and fallback

- **Primary:** interactive 3D preview (mouse orbit, keyboard focus on sidebar controls).
- **Fallback:** each exhibit directory includes `summary.md` (human-readable object counts and caveats) and `scene.json` for tooling.
- **No WebGL:** use the summary pages or open `scene.json` in the inspector CLI:

```bash
uv run universe inspect docs/exhibit/solar-system/scene.json
```

## Licensing note

Three.js is loaded from [jsDelivr](https://www.jsdelivr.com/) at preview generation time (`src/universe/preview/static_html.py`). Scene data is project-authored procedural output, not copyrighted survey data.

## Regenerate committed artifacts

```bash
uv run python scripts/build_portfolio_exhibit.py
uv run python scripts/build_portfolio_exhibit.py --check   # CI drift gate
```

Seeds are fixed in `scripts/build_portfolio_exhibit.py` for reproducibility.