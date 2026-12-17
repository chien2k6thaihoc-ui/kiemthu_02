"""Page Object trang kết quả tìm kiếm (/search)."""

import config
from pages.base_page import BasePage


class SearchPage(BasePage):
    path = "/search"

    RESULT_LINK = ".product-list a[href^='/products'], [class*='product-grid'] a[href^='/products']"
    EMPTY_MESSAGE = "Không tìm thấy"
    RESULT_COUNT = "sản phẩm"

    def open_keyword(self, keyword):
        """Mở trang kết quả tìm kiếm trực tiếp bằng URL (?q=...)."""
        self.page.goto(
            config.BASE_URL + config.SEARCH_URL.format(keyword=keyword),
            wait_until="domcontentloaded",
            timeout=config.NAV_TIMEOUT,
        )
        self.wait_loaded()
        return self

    def result_links(self):
        links = self.page.eval_on_selector_all(
            self.RESULT_LINK, "els => els.map(e => e.getAttribute('href'))"
        )
        return [href for href in dict.fromkeys(links) if href]

    def result_count(self):
        return len(self.result_links())

    def has_no_result_message(self):
        return self.EMPTY_MESSAGE in self.body_text()

    def title_contains(self, keyword):
        return keyword.lower() in self.title().lower()
