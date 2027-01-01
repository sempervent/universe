# A08 COSMOS — Portfolio Wave 2 agent report

**Repository:** [sempervent/universe](https://github.com/sempervent/universe)  
**Branch:** `docs-portfolio-wave2-2027`  
**Mission:** Public presentation under `/universe/` prefix; static Three.js exhibit; Pages workflow prepared without deploy.

## Delivered

| Item | Location |
|------|----------|
| MkDocs portfolio home + science/fiction boundary | `docs/index.md`, `docs/portfolio/*.md` |
| Committed static exhibits (solar + Scene 001) | `docs/exhibit/*/preview.html` |
| Reproducible exhibit script + CI drift gate | `scripts/build_portfolio_exhibit.py` |
| Pages workflow (build only; deploy disabled) | `.github/workflows/pages.yml` |
| Python CI | `.github/workflows/ci.yml` |
| Tests | `tests/test_portfolio_exhibit.py` |

## Verification (local)

```bash
uv sync --group dev
uv run python scripts/build_portfolio_exhibit.py --check
uv run mkdocs build --strict
uv run pytest -q
```

## Science vs game fiction

Documented explicitly in `docs/portfolio/science-vs-fiction.md`: procedural astrophysical scaffolding and caveats vs telescope progression, RP economy, and speculative instruments.

## Pages deploy

**Not enabled.** `deploy` job uses `if: false`. Owner steps in `docs/portfolio/deployment.md`.

## Evidence path

Baseline artifacts directory `wave2/cosmos/` was empty; evidence is generated exhibit bytes + workflow in this branch.

## PR

https://github.com/sempervent/universe/pull/1 (update if number differs)