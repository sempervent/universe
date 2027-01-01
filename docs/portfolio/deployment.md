# GitHub Pages (project site)

Public URL: **`https://sempervent.github.io/universe/`**

## Current status

- MkDocs source: `docs/` + `mkdocs.yml` (`site_url` set to the `/universe/` prefix).
- Static Three.js exhibits: `docs/exhibit/*/preview.html` (no backend).
- Workflow: `.github/workflows/pages.yml` builds on pull requests and `main` pushes.
- Pull requests upload a review artifact (`mkdocs-site`) and do not publish.
- Pushes to `main`, and `workflow_dispatch` on `main`, run the deploy job. That job downloads the built `site/` and publishes it to GitHub Pages.

## Local preview (same prefix behavior)

```bash
uv sync --group dev
uv run python scripts/build_portfolio_exhibit.py --check
uv run mkdocs build --strict
python -m http.server 8765 --directory site
# Open http://127.0.0.1:8765/  for the built files.
# GitHub project Pages serves the same tree under /universe/.
mkdocs serve
```

`mkdocs serve` uses `site_url` for absolute links; exhibit HTML uses relative asset paths and works under the project prefix.

## Cross-links

- [Parent site](https://sempervent.github.io/)
- [Source repository](https://github.com/sempervent/universe)
