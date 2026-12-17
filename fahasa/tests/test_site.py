"""Low-frequency, read-only HTML checks. Each public URL is read at most once."""
import unittest
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, build_opener

from bs4 import BeautifulSoup


class NoRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class FahasaTests(unittest.TestCase):
    html_dir = None

    @classmethod
    def setUpClass(cls):
        cls.pages = {}
        cls.blocked = None

    def page(self, path):
        if path in self.pages:
            return self.pages[path]
        if self.html_dir:
            name = path.strip("/") or "index"
            source = self.html_dir / (name if name.endswith(".html") else name + ".html")
            if not source.is_file():
                self.skipTest(f"Missing local page: {source.name}")
            soup = BeautifulSoup(source.read_bytes(), "html.parser", from_encoding="utf-8")
            if soup.title and "just a moment" in soup.title.get_text().casefold():
                self.skipTest("Local file contains a verification page")
            self.pages[path] = soup
            return soup
        if self.blocked:
            self.skipTest(self.blocked)
        url = "https://www.fahasa.com" + path
        try:
            with build_opener(NoRedirects()).open(url, timeout=20) as response:
                self.assertEqual(response.status, 200, url)
                self.assertEqual(response.headers.get_content_type(), "text/html", url)
                soup = BeautifulSoup(response.read(), "html.parser", from_encoding="utf-8")
        except HTTPError as exc:
            if exc.code not in (403, 429) and exc.headers.get("cf-mitigated") != "challenge":
                raise
            type(self).blocked = f"Access restricted at {path}: HTTP {exc.code}. Stopped live requests."
            self.skipTest(self.blocked)
        if soup.title and "just a moment" in soup.title.get_text().casefold():
            type(self).blocked = f"Verification page at {path}. Stopped live requests."
            self.skipTest(self.blocked)
        self.pages[path] = soup
        return soup

    def content(self, path):
        soup = self.page(path)
        soup = soup.select_one("main") or soup
        return " ".join(soup.get_text(" ", strip=True).casefold().split())

    def test_fhs_01_01_home_title(self):
        page = self.page("/")
        self.assertIsNotNone(page.title)
        self.assertIn("fahasa", page.title.get_text().casefold())

    def test_fhs_01_02_category_links(self):
        names = {a.get_text(" ", strip=True).casefold() for a in self.page("/").select("a[href]")}
        self.assertIn("sách trong nước", names)
        self.assertIn("văn học", names)

    def test_fhs_04_01_book_title(self):
        page = self.page("/nha-gia-kim-tai-ban-2025.html")
        self.assertIsNotNone(page.title)
        self.assertIn("nhà giả kim", page.title.get_text().casefold())

    def test_fhs_04_02_author(self):
        self.assertIn("paulo coelho", self.content("/nha-gia-kim-tai-ban-2025.html"))

    def test_fhs_07_01_faq(self):
        text = self.content("/cau-hoi-thuong-gap")
        self.assertIn("hướng dẫn đặt hàng", text)
        self.assertIn("vận chuyển", text)

    def test_fhs_07_02_order_link(self):
        self.assertTrue(self.page("/cau-hoi-thuong-gap").select('a[href*="/huong-dan-dat-hang"]'))
        self.assertIn("giỏ hàng", self.content("/huong-dan-dat-hang"))

    def test_fhs_07_04_quantity(self):
        self.assertIn("số lượng", self.content("/huong-dan-dat-hang"))

    def test_fhs_08_01_shipping(self):
        self.assertIn("vận chuyển", self.content("/phuong-thuc-van-chuyen"))

    def test_fhs_09_02_book_defect(self):
        self.assertIn("thiếu trang", self.content("/doi-tra-hang"))

    def test_fhs_09_06_refund(self):
        text = self.content("/doi-tra-hang")
        self.assertIn("hoàn tiền", text)
        self.assertIn("thanh toán", text)
