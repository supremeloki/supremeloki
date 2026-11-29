from profile_cards.svg import MIN_BYTES, is_svg, is_usable, problems

PAYLOAD = b'<svg xmlns="http://www.w3.org/2000/svg">' + b"<rect/>" * 400 + b"</svg>"


def test_a_real_card_is_usable():
    assert len(PAYLOAD) > MIN_BYTES
    assert problems(PAYLOAD) == []
    assert is_usable(PAYLOAD)


def test_a_tiny_card_is_rejected():
    assert "too small" in " ".join(problems(b"<svg/>"))


def test_html_is_not_an_svg():
    assert not is_svg(b"<!doctype html><html></html>")
    assert not is_usable(b"<html>" + b"x" * 4000 + b"</html>")


def test_the_upstream_error_page_is_rejected():
    payload = b'<svg xmlns="http://www.w3.org/2000/svg">' + b"y" * 3000 + b"Something went wrong</svg>"
    assert any("error marker" in item for item in problems(payload))


def test_every_reason_is_reported_at_once():
    found = problems(b"<!doctype html>Something went wrong")
    assert any(item.startswith("too small") for item in found)
    assert "not an svg" in found
    assert any("something went wrong" in item for item in found)
