"""Canonical JSON float stabilization for cross-platform exhibit bytes."""

from __future__ import annotations

from universe.export.canonical_json import canonical_float, dumps_canonical, normalize_json_numbers


class TestCanonicalFloat:
    def test_near_ulps_snap_together(self) -> None:
        mac = 1.3366759829392414e-11
        linux = 1.3366759829392411e-11
        assert canonical_float(mac) == canonical_float(linux)

    def test_mpc_coords_snap(self) -> None:
        a = 1.4884318217343746
        b = 1.488431821734375
        assert canonical_float(a) == canonical_float(b)


class TestDumpsCanonical:
    def test_nested_payload_stable(self) -> None:
        payload = {
            "objects": [
                {"position_mpc": {"x": 1.4884318217343746, "y": 0.0, "z": -4.1}},
            ],
        }
        normalized = normalize_json_numbers(payload)
        x = normalized["objects"][0]["position_mpc"]["x"]
        assert x == canonical_float(1.488431821734375)
        assert dumps_canonical(payload, indent=2)
        assert dumps_canonical(payload, indent=2) == dumps_canonical(payload, indent=2)