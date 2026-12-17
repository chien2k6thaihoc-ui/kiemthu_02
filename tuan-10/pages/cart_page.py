"""Page Object trang giỏ hàng (/cart)."""

import re

import config
from pages.base_page import BasePage
from utils import normalize, parse_vnd


class CartPage(BasePage):
    path = config.CART_PATH

    EMPTY_TEXT = "Giỏ hàng của bạn đang trống"
    CART_TABLE = "table#cart-view"
    LINE_PRODUCT = ".cart-col-product"
    LINE_PRICE = ".cart-col-price"
    QTY_INPUT = "input[name='quantity'].quantity-mini"
    QTY_PLUS = ".btn-right-quantity"
    QTY_MINUS = ".btn-left-quantity"
    REMOVE_LINK = "a[href*='quantity=0']"
    CHECKOUT_BUTTON = ".btncart-checkout"
    PROMO_BUTTON = "button:has-text('NHẬP KHUYẾN MÃI')"
    TOTAL_PATTERN = re.compile(r"Thành tiền\s*:?\s*([\d.,]+)₫")

    def is_empty(self):
        return self.EMPTY_TEXT in self.body_text()

    def goto_cart(self):
        return self.open().wait_loaded()

    def total_amount(self):
        """Đọc 'Thành tiền : 4,490,000₫' trong phần tóm tắt giỏ hàng."""
        match = self.TOTAL_PATTERN.search(normalize(self.body_text()))
        return parse_vnd(match.group(1)) if match else None

    def line_text(self):
        """Tên các sản phẩm đang có trong giỏ (khối .cart-col-product)."""
        items = self.page.locator(self.LINE_PRODUCT)
        return normalize(" | ".join(items.nth(i).inner_text() for i in range(items.count())))

    def quantity(self):
        field = self.page.locator(self.QTY_INPUT).first
        return field.input_value()

    def set_quantity_via_plus(self, times=1):
        """Bấm nút '+' để tăng số lượng (thao tác như người dùng)."""
        for _ in range(times):
            self.page.locator(self.QTY_PLUS).first.click()
            self.page.wait_for_timeout(2500)
        return self

    def set_quantity(self, value):
        """Nhập trực tiếp số lượng rồi Enter (site cập nhật bằng AJAX)."""
        field = self.page.locator(self.QTY_INPUT).first
        field.fill(str(value))
        field.press("Enter")
        self.page.wait_for_timeout(3000)
        return self

    def remove_all_items(self):
        """Xoá toàn bộ sản phẩm - dùng để dọn dẹp giỏ hàng sau test."""
        for _ in range(5):
            link = self.page.locator(self.REMOVE_LINK)
            if link.count() == 0:
                break
            try:
                with self.page.expect_navigation(timeout=config.NAV_TIMEOUT):
                    link.first.click()
            except Exception:
                self.page.wait_for_load_state("domcontentloaded")
            self.page.wait_for_timeout(1000)
        return self

    def remove_first_item(self):
        with self.page.expect_navigation(timeout=config.NAV_TIMEOUT):
            self.page.locator(self.REMOVE_LINK).first.click()
        self.page.wait_for_load_state("domcontentloaded", timeout=config.NAV_TIMEOUT)
        self.page.wait_for_timeout(800)
        return self

    def checkout_button_visible(self):
        return self.page.locator(self.CHECKOUT_BUTTON).first.is_visible()
