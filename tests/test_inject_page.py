"""Unit tests for page injection in the /inserate-by-url scraper (issue #48)."""

import pytest

from scrapers.inserate_by_url import inject_page

BASE = "https://www.kleinanzeigen.de"


@pytest.mark.parametrize(
    ("url", "page", "expected"),
    [
        # Issue #48: path keyword "klima" — page goes before the keyword
        (
            f"{BASE}/s-autos/volkswagen/klima/k0c216+autos.marke_s:volkswagen",
            2,
            f"{BASE}/s-autos/volkswagen/seite:2/klima/k0c216+autos.marke_s:volkswagen",
        ),
        (
            f"{BASE}/s-autos/golf/k0c216",
            3,
            f"{BASE}/s-autos/seite:3/golf/k0c216",
        ),
        # Existing page segment is replaced, not duplicated
        (
            f"{BASE}/s-autos/volkswagen/seite:5/klima/k0c216+autos.marke_s:volkswagen",
            2,
            f"{BASE}/s-autos/volkswagen/seite:2/klima/k0c216+autos.marke_s:volkswagen",
        ),
        # No keyword: page stays directly before the filter segment
        (
            f"{BASE}/s-wohnwagen-mobile/wohnwagen/c220",
            3,
            f"{BASE}/s-wohnwagen-mobile/wohnwagen/seite:3/c220",
        ),
        (
            f"{BASE}/s-autos/anzeige:angebote/preis::15000/c216+autos.marke_s:vw",
            2,
            f"{BASE}/s-autos/anzeige:angebote/preis::15000/seite:2/c216+autos.marke_s:vw",
        ),
        # Page 1 strips the page segment
        (
            f"{BASE}/s-autos/volkswagen/seite:4/klima/k0c216",
            1,
            f"{BASE}/s-autos/volkswagen/klima/k0c216",
        ),
        # Query string is kept
        (
            f"{BASE}/s-autos/golf/k0c216?sortingField=SORTING_DATE",
            2,
            f"{BASE}/s-autos/seite:2/golf/k0c216?sortingField=SORTING_DATE",
        ),
    ],
)
def test_inject_page(url: str, page: int, expected: str) -> None:
    assert inject_page(url, page) == expected
