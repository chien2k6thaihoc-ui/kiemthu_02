"""BasePage - lớp cha của mọi Page Object.

Chỉ giữ những thao tác thật sự dùng lại: mở trang, chờ trang ổn định, lấy text.
"""

from playwright.sync_api import expect

import config


class BasePage:
    path = "/"

    def __init__(self, page):
        self.page = page

    # --- điều hướng --------------------------------------------------------
    def open(self):
        """Mở trang theo `path` của lớp con rồi chờ DOM sẵn sàng."""
        self.page.goto(config.BASE_URL + self.path,
                       wait_until="domcontentloaded",
                       timeout=config.NAV_TIMEOUT)
        return self

    def url(self):
        return self.page.url

    def title(self):
        return self.page.title()

    def body_text(self):
        return self.page.locator("body").inner_text()

    def has_text(self, text):
        return text in self.body_text()

    # --- chờ ---------------------------------------------------------------
    def wait_loaded(self):
        """Chờ sự kiện load + một nhịp mạng ngắn cho các khối render bằng JS."""
        self.page.wait_for_load_state("load", timeout=config.NAV_TIMEOUT)
        self.page.wait_for_timeout(1200)
        return self

    def first_visible(self, selector):
        """Trả về locator đầu tiên đang hiển thị (site có nhiều bản sao mobile/desktop)."""
        locator = self.page.locator(selector)
        count = locator.count()
        for index in range(count):
            item = locator.nth(index)
            if item.is_visible():
                return item
        expect(locator.first).to_be_visible(timeout=config.DEFAULT_TIMEOUT)
        return locator.first
