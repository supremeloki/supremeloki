from pathlib import Path

from profile_cards import readme

ROOT = Path(__file__).resolve().parents[1]
TEXT = (ROOT / "README.md").read_text(encoding="utf-8")


def test_the_local_footer_assets_ship_with_the_repository():
    assert readme.local_assets(ROOT) == ["footer-light.svg", "footer.svg"]


def test_every_local_asset_is_used_by_the_readme():
    assert readme.unlinked_assets(TEXT, ROOT) == []


def test_the_footer_is_served_from_main():
    assert "main/assets/footer.svg" in TEXT
    assert "main/assets/footer-light.svg" in TEXT


def test_the_assets_are_svg():
    for name in readme.local_assets(ROOT):
        text = (ROOT / "assets" / name).read_text(encoding="utf-8")
        assert text.lstrip().startswith("<svg"), name
