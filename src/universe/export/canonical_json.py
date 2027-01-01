"""Cross-platform stable JSON for scene artifacts (CI drift gate)."""

from __future__ import annotations

import json
import math
from typing import Any

# 13 significant digits keeps Mpc/AU/redshift coords identical across Linux vs macOS
# IEEE-754 runtimes that differ only at the last ulps of float64.
_SIGFIGS = 13


def canonical_float(value: float) -> float:
    """Snap a float to a portable significant-figure representation."""
    if not math.isfinite(value):
        msg = f"Non-finite float cannot be exported: {value!r}"
        raise ValueError(msg)
    if value == 0.0:
        return 0.0
    return float(format(value, f".{_SIGFIGS}g"))


def normalize_json_numbers(value: Any) -> Any:
    """Recursively canonicalize floats for deterministic scene.json bytes."""
    if isinstance(value, float):
        return canonical_float(value)
    if isinstance(value, dict):
        return {k: normalize_json_numbers(v) for k, v in value.items()}
    if isinstance(value, list):
        return [normalize_json_numbers(v) for v in value]
    return value


def dumps_canonical(obj: Any, *, indent: int | None = 2) -> str:
    """Serialize *obj* with stable float formatting for exhibit / CI checks."""
    payload = normalize_json_numbers(obj)
    return json.dumps(payload, indent=indent, ensure_ascii=False)