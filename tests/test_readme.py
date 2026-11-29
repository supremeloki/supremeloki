from pathlib import Path

from profile_cards import readme

ROOT = Path(__file__).resolve().parents[1]
TEXT = (ROOT / "README.md").read_text(encoding="utf-8")


def test_the_readme_points_at_known_branches():
    assert readme.unknown_branches(TEXT) == []


def test_every_published_card_is_embedded():
    assert readme.missing_cards(TEXT) == []


def test_the_cards_are_read_from_the_output_branches():
    branches = {readme.split(path)[0] for path in readme.references(TEXT)}
    assert {"stats-output", "snake-output", "pacman-output"} <= branches


def test_a_typo_in_a_branch_is_caught():
    text = '<img src="https://raw.githubusercontent.com/supremeloki/supremeloki/stat-output/stats.svg">'
    assert readme.unknown_branches(text) == ["stat-output/stats.svg"]


def test_a_missing_branch_slashes_path_is_reported():
    assert readme.split("stats-output/stats.svg") == ("stats-output", "stats.svg")
