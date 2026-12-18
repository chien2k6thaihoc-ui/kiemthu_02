"""Browser checks for public Fahasa pages."""
import argparse
import sys
import unittest
from pathlib import Path
from urllib.parse import urlsplit

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE = "https://www.fahasa.com"
BOOK = "/nha-gia-kim-tai-ban-2025.html"


class FahasaBrowserTests(unittest.TestCase):
    evidence = Path("fahasa-artifacts/selenium")
    headed = False

    @classmethod
    def setUpClass(cls):
        cls.evidence.mkdir(parents=True, exist_ok=True)
        options = webdriver.ChromeOptions()
        if not cls.headed:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,960")
        cls.driver = webdriver.Chrome(options=options)
        cls.addClassCleanup(cls.driver.quit)
        cls.driver.set_page_load_timeout(35)
        cls.wait = WebDriverWait(cls.driver, 12)
        cls.blocked = None

    def check_access(self):
        title = self.driver.title.casefold()
        body = self.driver.find_element(By.TAG_NAME, "body").text.casefold()
        if any(v in title for v in ("just a moment", "access denied", "attention required", "403 forbidden")) or any(
            v in body for v in (
                "verify you are human", "checking your browser", "you have been blocked",
                "this request was blocked", "error 403", "403 forbidden", "error 1015"
            )
        ):
            self.driver.save_screenshot(str(self.evidence / "access-restricted.png"))
            type(self).blocked = f"Browser received an access restriction at {self.driver.current_url}"
            self.skipTest(self.blocked)

    def visit(self, path):
        if self.blocked:
            self.skipTest(self.blocked)
        self.driver.get(BASE + path)
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        self.check_access()
        self.assertEqual(urlsplit(self.driver.current_url).hostname, "www.fahasa.com")

    def test_fhs_01_01_home_and_search_control(self):
        self.visit("/")
        self.assertIn("fahasa", self.driver.title.casefold())
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='q']")))
        self.driver.save_screenshot(str(self.evidence / "home.png"))

    def test_fhs_01_02_category_navigation_exists(self):
        self.visit("/")
        links = {a.get_attribute("textContent").strip().casefold()
                 for a in self.driver.find_elements(By.CSS_SELECTOR, "a[href]")}
        self.assertIn("sách trong nước", links)
        self.assertIn("văn học", links)

    def test_fhs_02_01_public_search(self):
        self.visit("/")
        query = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[name='q']")))
        query.clear()
        query.send_keys("Nhà Giả Kim", Keys.ENTER)
        self.wait.until(EC.url_changes(BASE + "/"))
        self.check_access()
        book = self.wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "a[href*='nha-gia-kim']")
        ))
        self.assertIn("nha-gia-kim", book.get_attribute("href"))

    def test_fhs_04_01_book_title(self):
        self.visit(BOOK)
        self.assertIn("nhà giả kim", self.driver.title.casefold())
        self.driver.save_screenshot(str(self.evidence / "book.png"))

    def test_fhs_07_02_faq_links_to_order_guide(self):
        self.visit("/cau-hoi-thuong-gap")
        link = self.wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "a[href*='/huong-dan-dat-hang']")
        ))
        self.assertIn("/huong-dan-dat-hang", link.get_attribute("href"))
        self.visit("/huong-dan-dat-hang")
        self.assertIn("giỏ hàng", self.driver.find_element(By.TAG_NAME, "body").text.casefold())

    def test_fhs_10_04_narrow_width_has_no_page_overflow(self):
        original = self.driver.get_window_size()
        self.addCleanup(self.driver.set_window_size, original["width"], original["height"])
        self.driver.set_window_size(390, 844)
        self.visit(BOOK)
        width, scroll_width = self.driver.execute_script(
            "return [document.documentElement.clientWidth, document.documentElement.scrollWidth]"
        )
        self.assertLessEqual(scroll_width, width + 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--headed", action="store_true")
    parser.add_argument("--evidence-dir", type=Path, default=FahasaBrowserTests.evidence)
    args = parser.parse_args()
    FahasaBrowserTests.headed = args.headed
    FahasaBrowserTests.evidence = args.evidence_dir
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(FahasaBrowserTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    skipped = len(result.skipped)
    failed = len(result.failures) + len(result.errors)
    print(f"Selenium: {max(0, result.testsRun - skipped - failed)} PASS, {failed} FAIL/ERROR, {skipped} SKIP")
    sys.exit(1 if not result.wasSuccessful() else 2 if skipped else 0)
