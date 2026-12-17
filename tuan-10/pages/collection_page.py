"""Page Object trang danh mục sản phẩm (/collections/...)."""

import config
from pages.base_page import BasePage
from utils import parse_vnd


class CollectionPage(BasePage):
    path = config.COLLECTION_PATH

    CARD = ".mulgati-product-card"
    CARD_LINK = ".mulgati-product-card a[href^='/products']"
    CARD_PRICE = ".mulgati-product-card__price-current"
    CARD_IMAGE = ".mulgati-product-card img"
    SORT_SELECT = "select#collection-sort-by"
    FILTER_BAR = ".mulgati-filter-bar"
    FILTER = ".mulgati-filter"
    FILTER_SIZE = ".mulgati-filter--size"
    FILTER_OPTION = "label.mulgati-filter__option"
    LOAD_MORE = "button.load-more"

    def card_count(self):
        self.page.locator(self.CARD).first.wait_for(state="visible",
                                                    timeout=config.DEFAULT_TIMEOUT)
        return self.page.locator(self.CARD).count()

    def product_hrefs(self):
        links = self.page.eval_on_selector_all(
            self.CARD_LINK, "els => els.map(e => e.getAttribute('href'))"
        )
        return [href for href in dict.fromkeys(links) if href]

    def prices(self):
        """Danh sách giá hiện tại của các card (số nguyên VND)."""
        raw = self.page.eval_on_selector_all(
            self.CARD_PRICE, "els => els.map(e => e.innerText)"
        )
        return [parse_vnd(text) for text in raw]

    def sort_options(self):
        return self.page.eval_on_selector_all(
            f"{self.SORT_SELECT} option", "els => els.map(e => e.value)"
        )

    def signature(self, limit=3):
        """Dấu vân tay của vài card đầu (link + giá) - dùng để biết danh sách đã render lại."""
        return self.page.evaluate(
            """(limit) => [...document.querySelectorAll('.mulgati-product-card')]
                .slice(0, limit)
                .map(card => {
                    const link = card.querySelector("a[href^='/products']");
                    const price = card.querySelector('.mulgati-product-card__price-current');
                    return (link ? link.getAttribute('href') : '') + '::' +
                           (price ? price.innerText.trim() : '');
                }).join('|')""",
            limit,
        )

    def sort_by(self, value):
        """Chọn kiểu sắp xếp. Site cập nhật danh sách bằng AJAX nên phải chờ dữ liệu đổi.

        Script của theme có lúc chưa sẵn sàng ngay khi trang vừa tải, nên thử lại
        tối đa 2 lần (mỗi lần đều chờ dữ liệu thật đổi, không sleep mù).
        """
        ascending = value == "price-ascending"
        for attempt in range(2):
            before = self.signature()
            self.page.select_option(self.SORT_SELECT, value)
            if self.wait_until_sorted(ascending, timeout=12000 if attempt == 0 else 8000):
                return self
            # Phát lại sự kiện change: một số theme không nghe thao tác select của Playwright.
            self.page.dispatch_event(self.SORT_SELECT, "change")
            if self.wait_until_sorted(ascending, timeout=8000):
                return self
            if self.signature() != before:
                return self
        return self

    def wait_until_sorted(self, ascending=True, timeout=12000):
        """Chờ tới khi 10 giá đầu đã đúng thứ tự. Trả về True nếu đạt."""
        try:
            self.page.wait_for_function(
                """(asc) => {
                    const prices = [...document.querySelectorAll('.mulgati-product-card__price-current')]
                        .slice(0, 10)
                        .map(el => parseInt(el.innerText.replace(/[^0-9]/g, ''), 10));
                    if (prices.length < 2) return false;
                    const sorted = [...prices].sort((a, b) => asc ? a - b : b - a);
                    return prices.join(',') === sorted.join(',');
                }""",
                arg=ascending,
                timeout=timeout,
            )
            return True
        except Exception:
            return False

    def filter_titles(self):
        return self.page.eval_on_selector_all(
            f"{self.FILTER} summary", "els => els.map(e => e.innerText.trim())"
        )

    def images_without_alt(self):
        return self.page.eval_on_selector_all(
            self.CARD_IMAGE, "els => els.filter(e => !e.getAttribute('alt')).length"
        )

    # --- Lọc và tải thêm --------------------------------------------------
    def size_filter_options(self):
        """Danh sách kích cỡ có trong nhóm lọc 'Kích cỡ'."""
        return self.page.eval_on_selector_all(
            f"{self.FILTER_SIZE} label[data-filter]",
            "els => els.map(e => e.getAttribute('data-filter'))",
        )

    def filter_option_count(self):
        """Tổng số lựa chọn lọc trên thanh lọc (mọi nhóm)."""
        return self.page.locator(f"{self.FILTER_BAR} {self.FILTER_OPTION}").count()

    def load_more_visible(self):
        return self.page.locator(self.LOAD_MORE).count() > 0

    def load_more(self):
        """Bấm 'Xem thêm' - danh sách nối thêm sản phẩm bằng AJAX."""
        before = self.page.locator(self.CARD).count()
        self.page.locator(self.LOAD_MORE).first.click()
        self.page.wait_for_function(
            """(before) => document.querySelectorAll('.mulgati-product-card').length > before""",
            arg=before,
            timeout=config.DEFAULT_TIMEOUT,
        )
        return before
