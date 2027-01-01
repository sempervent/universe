# GitHub Pages (project site)

Expected public URL when enabled: **`https://sempervent.github.io/universe/`**

## Current status (Wave 2 portfolio)

- MkDocs source: `docs/` + `mkdocs.yml` (`site_url` set to the `/universe/` prefix).
- Static Three.js exhibits: `docs/exhibit/*/preview.html` (no backend).
- Workflow: `.github/workflows/pages.yml` **builds on pull requests and `main` pushes**.
- **Deploy job is disabled** (`if: false`) until the owner explicitly enables publication.

## Owner enablement checklist (do not run without authorization)

1. Repository **Settings → Pages → Build and deployment → Source: GitHub Actions**.
2. Review PR for exhibit licensing and science/fiction copy.
3. In `.github/workflows/pages.yml`, change the `deploy` job condition from `if: false` to:

   ```yaml
   if: github.ref == 'refs/heads/main' && github.event_name == 'push'
   ```

   (or gate on `workflow_dispatch` with a boolean input).

4. Merge to `main` and confirm `https://sempervent.github.io/universe/` serves `index.html` (not 404).
5. Spot-check exhibit links load under `/universe/exhibit/...`.

## Local preview (same prefix behavior)

```bash
uv sync --group dev
uv run python scripts/build_portfolio_exhibit.py --check
uv run mkdocs build --strict
python -m http.server 8765 --directory site
# Open http://127.0.0.1:8765/universe/  (site_url simulation — use `mkdocs serve` for dev)
mkdocs serve
```

`mkdocs serve` uses `site_url` for absolute links; exhibit HTML uses relative asset paths and works under the project prefix.

## Cross-links

- [Parent site](https://sempervent.github.io/)
- [Source repository](https://github.com/sempervent/universe)