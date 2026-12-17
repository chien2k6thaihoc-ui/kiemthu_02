"""Page Object trang chủ Mulgati."""

import config
from pages.base_page import BasePage


class HomePage(BasePage):
    path = config.HOME_PATH

    # Locator ---------------------------------------------------------------
    LOGO = "header a[href='/']"
    MAIN_MENU_LINK = "header a[href^='/collections'], header a[href^='/pages'], header a[href^='/blogs']"
    SEARCH_TRIGGER = ".js-open-search-drawer"
    MOBILE_MENU_BUTTON = "#mobile-menu-button"
    MOBILE_MENU_ROW = ".mobile-menu-row"
    MOBILE_MENU_DRAWER = "#mobile-menu-drawer"
    BACK_TO_TOP = ".back-to-top"

    # Hành động -------------------------------------------------------------
    def menu_hrefs(self):
        """Danh sách href menu chính trong header (đã bỏ trùng, bỏ rỗng)."""
        hrefs = self.page.eval_on_selector_all(
            self.MAIN_MENU_LINK, "els => els.map(e => e.getAttribute('href'))"
        )
        return [href for href in dict.fromkeys(hrefs) if href and href.startswith("/")]

    def logo_is_visible(self):
        return self.first_visible(self.LOGO).is_visible()

    def scroll_to_bottom(self):
        self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        self.page.wait_for_timeout(800)

    def open_search_drawer(self):
        """Bấm icon tìm kiếm ở header (BUG-01: hiện drawer không mở trên desktop)."""
        self.first_visible(self.SEARCH_TRIGGER).click()
        self.page.wait_for_timeout(1200)
        return self

    def search_drawer_state(self):
        """Trạng thái drawer tìm kiếm: có bị khoá (inert) và có nằm trong màn hình không."""
        return self.page.evaluate(
            """() => {
                const d = document.querySelector('#search-drawer');
                if (!d) return null;
                const box = d.getBoundingClientRect();
                return {
                    inert: d.hasAttribute('inert'),
                    in_viewport: box.x >= 0 && box.x < window.innerWidth && box.width > 0,
                    x: Math.round(box.x),
                };
            }"""
        )

    def open_mobile_menu(self):
        self.first_visible(self.MOBILE_MENU_BUTTON).click()
        self.page.wait_for_timeout(1500)
        return self

    def mobile_menu_items(self):
        rows = self.page.locator(self.MOBILE_MENU_ROW)
        return [rows.nth(i).inner_text().strip() for i in range(rows.count())]

    def mobile_menu_is_open(self):
        drawer = self.page.locator(self.MOBILE_MENU_DRAWER)
        return drawer.count() > 0 and drawer.first.is_visible()

    def no_horizontal_overflow(self):
        """True nếu trang không bị cuộn ngang (responsive không bị tràn)."""
        return self.page.evaluate(
            "() => document.documentElement.scrollWidth <= window.innerWidth + 1"
        )
