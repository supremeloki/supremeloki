"""Check that every card the README embeds can actually resolve.

The profile renders whatever the README points at, so a typo in a branch name
shows up as a broken image on the public profile. This module turns that into a
test failure instead.
"""

from __future__ import annotations

import re
from pathlib import Path

RAW = "https://raw.githubusercontent.com/supremeloki/supremeloki/"
BRANCHES = ("main", "stats-output", "snake-output", "pacman-output")
REQUIRED = {
    "stats-output/stats.svg",
    "stats-output/languages.svg",
    "snake-output/snake-light.svg",
    "snake-output/snake-dark.svg",
    "pacman-output/pacman-contribution-graph.svg",
    "pacman-output/pacman-contribution-graph-dark.svg",
}

REFERENCE = re.compile('(?:src|srcset)="(https://raw\\.githubusercontent\\.com/[^"]+)')


def remote_paths(text: str) -> list[str]:
    """The path after the branch for every raw.githubusercontent link."""
    paths = []
    for url in REFERENCE.findall(text):
        if not url.startswith(RAW):
            paths.append(url)
            continue
        paths.append(url[len(RAW) :])
    return paths


def references(text: str) -> list[str]:
    """Every ``branch/path`` pair the README embeds."""
    return [path for path in remote_paths(text) if not path.startswith("http")]


def split(path: str) -> tuple[str, str]:
    branch, _, rest = path.partition("/")
    return branch, rest


def unknown_branches(text: str) -> list[str]:
    return [path for path in references(text) if split(path)[0] not in BRANCHES]


def missing_cards(text: str) -> list[str]:
    found = set(references(text))
    return sorted(REQUIRED - found)


def local_assets(root: Path) -> list[str]:
    folder = root / "assets"
    return sorted(entry.name for entry in folder.iterdir() if entry.is_file()) if folder.is_dir() else []


def unlinked_assets(text: str, root: Path) -> list[str]:
    return [name for name in local_assets(root) if name not in text]
