# Discovery loop (local prototype)

The **observe → discover → upgrade** loop is implemented in Python game logic and optional frontends. It is **not** part of the static Pages exhibit (no server, no bundled save state on Pages).

## Minimal CLI loop (solar tutorial)

```bash
uv run universe generate solar-system --seed local-sky --out data/generated/solar-system

uv run universe game init \
  --name "Hydrogen Ghost Institute" \
  --entity-type private_institute \
  --motto "Listening for the old light." \
  --out data/generated/game-state.json

uv run universe game observe \
  --scene data/generated/solar-system/scene.json \
  --state data/generated/game-state.json \
  --out data/generated/game-state.json

uv run universe game status --state data/generated/game-state.json
uv run universe game upgrade \
  --state data/generated/game-state.json \
  --tier ground_optical \
  --out data/generated/game-state.json
```

## One-command demo surfaces

```bash
# Godot bundle (preferred playtest)
uv run universe demo godot --reset

# Browser telescope UI (local HTML file)
uv run universe demo html --open
```

## Automated balance evidence

```bash
uv run universe game playtest \
  --scenario solar_tutorial_basic \
  --entity-type backyard_observatory \
  --seed local-sky \
  --out data/generated/playtests/solar_tutorial_basic.json
```

See `docs/balance-playtesting.md` for matrix runs. Playtests validate **game economy**, not astrophysical accuracy.

## Fiction reminder

Instrument tiers include speculative endgame devices. Research points and survey progress are **game mechanics** — see [Science vs game fiction](science-vs-fiction.md).