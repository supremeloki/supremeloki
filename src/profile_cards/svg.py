"""The SVG checks that the card workflows rely on."""

from __future__ import annotations

MIN_BYTES = 2000
ERROR_MARKERS = (
    "something went wrong",
    "internal server error",
    "rate limit",
    "<!doctype html",
)


def is_svg(payload: bytes) -> bool:
    """True when the payload is XML that contains an ``<svg`` element."""
    return b"<svg" in payload.lower()


def problems(payload: bytes) -> list[str]:
    """Every reason to reject ``payload``, empty when it is a usable card."""
    found: list[str] = []
    if len(payload) < MIN_BYTES:
        found.append(f"too small: {len(payload)} bytes")
    if not is_svg(payload):
        found.append("not an svg")
    text = payload.decode("utf-8", "replace").lower()
    for marker in ERROR_MARKERS:
        if marker in text:
            found.append(f"error marker: {marker}")
    return found


def is_usable(payload: bytes) -> bool:
    return not problems(payload)
