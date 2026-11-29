"""Fetch the stat cards and refuse to publish a broken one.

The workflow used to do this in bash; a rejected card silently overwrote a good
one whenever the upstream renderer returned an HTML error page. The retry loop
now lives here so it can be tested.
"""

from __future__ import annotations

import time
import urllib.request
from pathlib import Path

from .svg import problems

BASE = "https://github-readme-stats.vercel.app/api"
USERNAME = "supremeloki"

CARD_SOURCES = {
    "stats.svg": (
        f"{BASE}?username={USERNAME}&hide_title=false&hide_rank=false"
        "&show_icons=true&count_private=true&theme=dracula&locale=en&hide_border=false"
    ),
    "languages.svg": (
        f"{BASE}/top-langs/?username={USERNAME}&locale=en&hide_title=false"
        "&layout=compact&card_width=320&langs_count=5&theme=dracula&hide_border=false"
    ),
}

ATTEMPTS = 5
DELAY_SECONDS = 10
TIMEOUT_SECONDS = 30


class CardError(RuntimeError):
    """A card could not be fetched or failed validation on every attempt."""


def fetch(url: str, timeout: int = TIMEOUT_SECONDS) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "profile-cards"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


def fetch_card(
    url: str,
    attempts: int = ATTEMPTS,
    delay: float = DELAY_SECONDS,
    fetch_one=fetch,
    sleep=time.sleep,
) -> bytes:
    last: list[str] = ["no attempt was made"]
    for attempt in range(1, attempts + 1):
        try:
            payload = fetch_one(url)
        except Exception as error:  # noqa: BLE001 - every failure is retried
            last = [f"request failed: {error}"]
        else:
            last = problems(payload)
            if not last:
                return payload
        if attempt < attempts:
            sleep(delay)
    raise CardError(f"{url}: {', '.join(last)}")


def collect(
    destination: Path,
    sources: dict[str, str] | None = None,
    attempts: int = ATTEMPTS,
    delay: float = DELAY_SECONDS,
    fetch_one=fetch,
    sleep=time.sleep,
) -> dict[str, int]:
    """Write every card to ``destination`` and return the bytes written."""
    destination.mkdir(parents=True, exist_ok=True)
    written: dict[str, int] = {}
    for name, url in (sources or CARD_SOURCES).items():
        payload = fetch_card(url, attempts, delay, fetch_one, sleep)
        (destination / name).write_bytes(payload)
        written[name] = len(payload)
    return written
