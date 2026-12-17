import unittest
from urllib.parse import urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from bs4 import BeautifulSoup

BASE_URL = "https://www.mulgati.com"
CATEGORY_PATH = "/collections/giay-da-nam"
TERM = "loafer"
NO_MATCH = "qa-no-match-8f4bf272"


class NoRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def product_links(page):
    return page.select('a[href^="/products/"][aria-label]')


def search_path(term):
    return "/search?" + urlencode({"type": "product", "q": term})


class PublicPagesTests(unittest.TestCase):
    def read_page(self, path):
        parts = urlsplit(path)
        self.assertFalse(parts.scheme or parts.netloc, f"Expected a site-relative path: {path}")
        self.assertTrue(path.startswith("/") and not path.startswith("//"), path)
        request = Request(BASE_URL + path, headers={"User-Agent": "MulgatiCourseQA/1.0"})
        with build_opener(NoRedirects()).open(request, timeout=20) as response:
            self.assertEqual(response.status, 200, path)
            self.assertEqual(response.headers.get_content_type(), "text/html", path)
            return BeautifulSoup(response.read(), "html.parser", from_encoding="utf-8")

    def test_mul_3_search_finds_a_relevant_product(self):
        results = self.read_page(search_path(TERM))
        labels = [link["aria-label"] for link in product_links(results)]
        self.assertTrue(
            any(TERM in label.casefold() for label in labels),
            f"No product label matched {TERM!r}: {labels}",
        )

    def test_mul_3_unknown_search_shows_empty_state(self):
        results = self.read_page(search_path(NO_MATCH))
        self.assertIn("Không tìm thấy nội dung bạn yêu cầu", results.get_text(" ", strip=True))
        self.assertFalse(product_links(results), "Unexpected product links on the empty results page")

    def test_mul_4_product_title_matches_the_catalog_card(self):
        catalog = self.read_page(CATEGORY_PATH)
        links = product_links(catalog)
        self.assertTrue(links, "No product cards found in the catalog")
        card = links[0]
        detail = self.read_page(card["href"])
        title = detail.find("h1")
        self.assertIsNotNone(title, f"No H1 on {card['href']}")
        self.assertEqual(title.get_text(" ", strip=True), " ".join(card["aria-label"].split()))

    def test_mul_5_home_links_to_mens_shoes(self):
        home = self.read_page("/")
        link = home.select_one(f'a[href="{CATEGORY_PATH}"]')
        self.assertIsNotNone(link, "Missing link to men's shoes from home")
        catalog = self.read_page(link["href"])
        title = catalog.find("h1")
        self.assertIsNotNone(title, "Missing catalog H1")
        self.assertEqual(title.get_text(" ", strip=True).casefold(), "giày da nam")
        self.assertTrue(product_links(catalog), "The catalog has no product cards")


if __name__ == "__main__":
    unittest.main(verbosity=2)
