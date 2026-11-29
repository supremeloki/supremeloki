import pytest

from profile_cards.cards import CARD_SOURCES, CardError, fetch_card

GOOD = b'<svg xmlns="http://www.w3.org/2000/svg">' + b"<rect/>" * 400 + b"</svg>"


def test_the_two_cards_have_urls():
    assert sorted(CARD_SOURCES) == ["languages.svg", "stats.svg"]
    for url in CARD_SOURCES.values():
        assert url.startswith("https://") and "username=supremeloki" in url


def test_a_good_card_returns_on_the_first_attempt():
    calls = []

    def fetch(url):
        calls.append(url)
        return GOOD

    assert fetch_card("u", attempts=3, delay=0, fetch_one=fetch, sleep=lambda _: None) == GOOD
    assert len(calls) == 1


def test_a_broken_card_is_retried_then_accepted():
    payloads = [b"<svg/>", GOOD]

    def fetch(url):
        return payloads.pop(0)

    result = fetch_card("u", attempts=3, delay=0, fetch_one=fetch, sleep=lambda _: None)
    assert result == GOOD
    assert payloads == []


def test_an_exhausted_card_raises():
    with pytest.raises(CardError, match="too small"):
        fetch_card("u", attempts=2, delay=0, fetch_one=lambda url: b"<svg/>", sleep=lambda _: None)


def test_a_network_error_is_retried():
    calls = []

    def fetch(url):
        calls.append(url)
        if len(calls) == 1:
            raise TimeoutError("slow")
        return GOOD

    assert fetch_card("u", attempts=2, delay=0, fetch_one=fetch, sleep=lambda _: None) == GOOD
    assert len(calls) == 2
