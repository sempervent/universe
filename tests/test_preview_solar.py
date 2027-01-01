"""Solar-system browser preview: honest cMpc data, usable display scale."""

from __future__ import annotations

import json
import math
import tempfile

from universe.export.scene_json import export_scene
from universe.preview.static_html import render_preview_html
from universe.procedural.region import generate_scene_001
from universe.procedural.solar_system import AU_TO_MPC, generate_solar_system


def test_solar_positions_remain_cmpc() -> None:
    scene = generate_solar_system(seed="local-sky")
    by_id = {o.id: o for o in scene.objects}
    earth = by_id["obs-earth"]
    moon = by_id["moon"]
    sun = by_id["sun"]

    earth_r = math.hypot(earth.position_mpc.x, earth.position_mpc.z)
    moon_r = math.hypot(moon.position_mpc.x, moon.position_mpc.z)
    assert sun.position_mpc.x == 0.0 and sun.position_mpc.z == 0.0
    assert abs(earth_r / AU_TO_MPC - 1.0) < 1e-9
    assert abs(moon_r / AU_TO_MPC - 1.00257) < 1e-9
    # Stored coordinates are Mpc, not raw AU.
    assert earth_r < 1e-10
    assert moon.properties["distance_au"] == 0.00257


def test_solar_preview_uses_solar_toggles_and_log_radial_display() -> None:
    html = render_preview_html(generate_solar_system(seed="local-sky"))
    assert "scene.json remains cMpc" in html
    assert "logCompressAu" in html
    assert "AU_TO_MPC" in html
    assert "key: 'planet'" in html
    assert "key: 'star'" in html
    assert "key: 'moon'" in html
    assert "TOGGLE_TYPES = IS_SOLAR ? SOLAR_TOGGLE_TYPES : DEEP_SKY_TOGGLE_TYPES" in html
    assert "vis[e.type] !== false" in html
    # Embedded payload keeps scientific units.
    assert "1.9392e-10" in html or "size_mpc" in html


def test_deep_field_preview_keeps_deep_sky_toggles() -> None:
    html = render_preview_html(generate_scene_001(seed="lyman-alpha-furnace"))
    assert "key: 'galaxy'" in html
    assert "key: 'lyman_alpha_blob'" in html
    assert "camera.position.set(55, 35, 70)" in html
    assert "SOLAR_TOGGLE_TYPES" in html


def test_solar_export_preview_matches_scene_types() -> None:
    scene = generate_solar_system(seed="local-sky")
    with tempfile.TemporaryDirectory() as tmp:
        artifacts = export_scene(scene, tmp)
        data = json.loads(artifacts["scene.json"].read_text())
        html = artifacts["preview.html"].read_text()
    types = {o["type"] for o in data["objects"]}
    assert types == {"star", "planet", "moon", "asteroid", "comet", "observatory"}
    for otype in types:
        assert f"key: '{otype}'" in html
    assert data["_units"]["position"].startswith("comoving Mpc")
