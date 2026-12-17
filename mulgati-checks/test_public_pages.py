import unittest
from urllib.error import HTTPError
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
    def read_page(self, path, *, status=200):
        parts = urlsplit(path)
        self.assertFalse(parts.scheme or parts.netloc, f"Expected a site-relative path: {path}")
        self.assertTrue(path.startswith("/") and not path.startswith("//"), path)
        request = Request(BASE_URL + path, headers={"User-Agent": "MulgatiCourseQA/1.0"})
        try:
            response = build_opener(NoRedirects()).open(request, timeout=20)
        except HTTPError as error:
            if error.code != status:
                raise
            response = error
        with response:
            self.assertEqual(response.status, status, path)
            self.assertEqual(response.headers.get_content_type(), "text/html", path)
            return BeautifulSoup(response.read(), "html.parser", from_encoding="utf-8")

    def test_mul_1_login_form_exposes_email_and_password(self):
        page = self.read_page("/account/login")
        email = page.select_one('input[name="customer[email]"][type="email"]')
        self.assertIsNotNone(email, "Missing login email field")
        form = email.find_parent("form")
        self.assertIsNotNone(form, "Email field is outside a form")
        self.assertIsNotNone(form.select_one('input[name="customer[password]"][type="password"]'))
        self.assertIsNotNone(form.select_one('[type="submit"]'), "Missing login submit control")

    def test_mul_2_new_guest_cart_displays_empty_state(self):
        page = self.read_page("/cart")
        self.assertIn("Giỏ hàng của bạn đang trống", page.get_text(" ", strip=True))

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

    def test_mul_5_unknown_category_displays_a_not_found_page(self):
        page = self.read_page(f"/collections/{NO_MATCH}", status=404)
        heading = page.find("h1")
        self.assertIsNotNone(heading, "Missing heading on not-found page")
        self.assertIn("không tìm thấy", heading.get_text(" ", strip=True).casefold())

    def test_mul_6_order_lookup_displays_its_public_form(self):
        page = self.read_page("/pages/tim-don-hang")
        phone = page.select_one('input[name="phone"]')
        self.assertIsNotNone(phone, "Missing phone field on order lookup")
        form = phone.find_parent("form")
        self.assertIsNotNone(form, "Order lookup phone field is outside a form")
        self.assertIsNotNone(form.select_one('input[name="name"]'), "Missing customer name field")
        submit = form.select_one('button[type="submit"]')
        self.assertIsNotNone(submit, "Missing order lookup submit control")
        self.assertIn("Tìm kiếm đơn hàng", submit.get_text(" ", strip=True))

    def test_mul_7_store_directory_has_the_expected_heading(self):
        page = self.read_page("/pages/he-thong-cua-hang-moi")
        heading = page.find("h1")
        self.assertIsNotNone(heading, "Missing store directory heading")
        self.assertIn("hệ thống cửa hàng", heading.get_text(" ", strip=True).casefold())

    def test_mul_9_promotion_collection_has_promoted_products(self):
        page = self.read_page("/collections/dang-khuyen-mai")
        heading = page.find("h1")
        self.assertIsNotNone(heading, "Missing promotion collection heading")
        self.assertIn("khuyến mại", heading.get_text(" ", strip=True).casefold())
        self.assertTrue(product_links(page), "No products displayed in the promotion collection")


if __name__ == "__main__":
    unittest.main(verbosity=2)
