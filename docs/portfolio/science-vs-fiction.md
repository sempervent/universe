# Science vs game fiction

`universe` deliberately mixes **documented astrophysical scaffolding** with **game systems**. This page states the boundary so portfolio readers do not confuse procedural art direction with survey science.

## Scientific scaffolding (data core)

| Topic | What we do | What we do *not* claim |
|-------|------------|-------------------------|
| Coordinates | Comoving Mpc/kpc, documented in [Science model](../science-model.md) | Peculiar velocities, light-travel time animation |
| Cosmic web | Seeded graph of nodes and filaments | Zel’dovich, DTFE, or hydrodynamic filaments |
| Objects | Typed models (LAB, quasar, magnetar, …) with metadata | Catalog-matched positions or fluxes |
| Scene 001 | z ≈ 3.1 protocluster *inspired* slice | MUSE/ALMA data products |
| Caveats | Listed in `scene.json` metadata and `summary.md` | Peer-reviewed reproduction |

Redshift jitter on individual objects is **cosmetic**, not peculiar-velocity modeling (see science model).

## Game fiction (play systems)

| Topic | Fiction purpose | Local-only pieces |
|-------|-----------------|-------------------|
| Telescope tiers | Progression pacing (naked eye → speculative instruments) | Godot / CLI / `telescope-ui.html` |
| Research points & surveys | Balance playtests, not funding models | Saved in `game-state.json` or browser localStorage |
| “Now-scope” and similar | Late-game speculative observer | Named in docs as non-physical |
| Discovery confidence | Game feel for multi-messenger bonuses | Rules in `src/universe/game/` |
| Entity naming | Flavor (institute, sky cult, …) | No effect on scene JSON physics |

## Browser preview vs game UI

- **`preview.html` (exhibit):** visualizes exported `scene.json` — science-forward modes, inspector, no RP economy.
- **Telescope UI / Godot:** wraps the same JSON in observation loops — see [Discovery loop (local)](discovery-loop.md).

When in doubt, trust `docs/science-model.md` and export metadata over in-game copy.