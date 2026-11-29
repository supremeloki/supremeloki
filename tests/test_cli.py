from pathlib import Path

import pytest

from profile_cards import cli
from profile_cards.cards import CardError


def fake_collect(destination: Path, **kwargs):
    destination.mkdir(parents=True, exist_ok=True)
    for name in ("stats.svg", "languages.svg"):
        (destination / name).write_bytes(b"<svg/>")
    return {name: 6 for name in ("stats.svg", "languages.svg")}


def test_both_cards_are_written(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(cli, "collect", fake_collect)
    assert cli.main(["--out", str(tmp_path), "--delay", "0"]) == 0
    assert sorted(p.name for p in tmp_path.iterdir()) == ["languages.svg", "stats.svg"]


def test_the_output_directory_is_created(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(cli, "collect", fake_collect)
    target = tmp_path / "deep" / "out"
    cli.main(["--out", str(target), "--delay", "0"])
    assert target.is_dir()


def test_a_rejected_card_exits_non_zero(tmp_path: Path, monkeypatch):
    def fail(*args, **kwargs):
        raise CardError("u: not an svg")

    monkeypatch.setattr(cli, "collect", fail)
    assert cli.main(["--out", str(tmp_path)]) == 1


def test_the_help_mentions_the_output_flag(capsys):
    with pytest.raises(SystemExit):
        cli.main(["--help"])
    assert "--out" in capsys.readouterr().out
