"""Page Object trang chi tiết sản phẩm (/products/...)."""

import config
from pages.base_page import BasePage
from utils import normalize, parse_vnd


class ProductPage(BasePage):
    path = config.PDP_PATH

    NAME = "h1"
    PRICE = ".pro-price"
    SIZE_LABEL = "label[for^='swatch-0-']"
    ADD_TO_CART = "#add-to-cart"
    BUY_NOW = "#buy-now"
    ADD_FORM = "form[action='/cart/add']"
    VARIANT_SELECT = "select#product-select"
    GALLERY_IMAGE = "[class*=product-image] img"
    RELATED_CARD = ".mulgati-product-card"
    SUCCESS_MODAL = "#success-cart-wanda"
    ERROR_MODAL = "#modal-error"

    def name(self):
        return normalize(self.first_visible(self.NAME).inner_text())

    def price_text(self):
        return normalize(self.first_visible(self.PRICE).inner_text())

    def price(self):
        return parse_vnd(self.price_text())

    def size_labels(self):
        labels = self.page.locator(self.SIZE_LABEL)
        return [labels.nth(i).inner_text().strip() for i in range(labels.count())]

    def choose_size(self, size):
        """Chọn size bằng cách bấm vào ô swatch (giống người dùng)."""
        self.page.locator(f"label[for='swatch-0-{size}']").first.click()
        self.page.wait_for_timeout(900)
        return self

    def add_button(self):
        return self.first_visible(self.ADD_TO_CART)

    def add_button_text(self):
        return normalize(self.add_button().inner_text())

    def add_button_disabled(self):
        return self.add_button().is_disabled()

    def click_add_to_cart(self):
        """Bấm nút THÊM VÀO GIỎ HÀNG (BUG-02: hiện nút không phát sinh request)."""
        self.add_button().click()
        self.page.wait_for_timeout(2500)
        return self

    def success_modal_visible(self):
        modal = self.page.locator(self.SUCCESS_MODAL)
        return modal.count() > 0 and modal.first.is_visible()

    def variant_options(self):
        return self.page.eval_on_selector_all(
            f"{self.VARIANT_SELECT} option", "els => els.map(e => e.textContent.trim())"
        )

    def add_via_form(self, variant_index=1):
        """Workaround đã kiểm chứng: submit form /cart/add của theme.

        Lý do: nút THÊM VÀO GIỎ HÀNG của theme không gửi request (BUG-02), nên để
        kiểm thử được luồng giỏ hàng ta gửi chính form mà nút đó đáng lẽ phải gửi.
        """
        options = self.page.locator(f"{self.VARIANT_SELECT} option")
        value = options.nth(variant_index).get_attribute("value")
        with self.page.expect_navigation(timeout=config.NAV_TIMEOUT):
            self.page.evaluate(
                """(value) => {
                    const select = document.querySelector('select#product-select');
                    select.value = value;
                    const form = document.querySelector("form[action='/cart/add']");
                    form.submit();
                }""",
                value,
            )
        self.page.wait_for_load_state("domcontentloaded", timeout=config.NAV_TIMEOUT)
        self.page.wait_for_timeout(1200)
        return value

    def visible_image_count(self):
        """Đếm ảnh sản phẩm thật sự hiển thị (ảnh lazy-load có thể còn là placeholder)."""
        return self.page.evaluate(
            """() => {
                const shown = el => {
                    const box = el.getBoundingClientRect();
                    return box.width > 0 && box.height > 0;
                };
                const inGallery = [...document.querySelectorAll('[class*=product-image] img')]
                    .filter(shown);
                if (inGallery.length) return inGallery.length;
                return [...document.querySelectorAll('img')].filter(img => shown(img) &&
                    /products\\//.test(img.getAttribute('data-src') || img.currentSrc || img.src))
                    .length;
            }"""
        )

    def related_count(self):
        return self.page.locator(self.RELATED_CARD).count()
