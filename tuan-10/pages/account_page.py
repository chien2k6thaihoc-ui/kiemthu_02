"""Page Object nhóm trang tài khoản: đăng nhập và đăng ký."""

import config
from pages.base_page import BasePage


class AccountPage(BasePage):
    path = config.LOGIN_PATH

    EMAIL = "#customer_email"
    PASSWORD = "#customer_password"
    SIGN_IN_BUTTON = ".btn.btn-signin"
    LOGGED_IN_MARKER = "Đăng xuất"

    # Đăng ký ---------------------------------------------------------------
    LAST_NAME = "#last_name"
    FIRST_NAME = "#first_name"
    REG_EMAIL = "#email"
    PHONE = "#phone"
    REG_PASSWORD = "#password"
    REGISTER_BUTTON = "#register-now"
    CAPTCHA = "[name='g-recaptcha-response']"

    def email_field_visible(self):
        return self.first_visible(self.EMAIL).is_visible()

    def password_is_masked(self):
        return self.first_visible(self.PASSWORD).get_attribute("type") == "password"

    def sign_in_button_visible(self):
        return self.first_visible(self.SIGN_IN_BUTTON).is_visible()

    def login(self, email, password):
        """Điền thông tin và bấm Đăng nhập. Chỉ dùng dữ liệu SAI để kiểm thử âm bản."""
        self.first_visible(self.EMAIL).fill(email)
        self.first_visible(self.PASSWORD).fill(password)
        try:
            with self.page.expect_navigation(timeout=config.NAV_TIMEOUT):
                self.first_visible(self.SIGN_IN_BUTTON).click()
        except Exception:
            # Một số trường hợp site báo lỗi tại chỗ, không điều hướng.
            self.page.wait_for_load_state("domcontentloaded")
        self.page.wait_for_timeout(2000)
        return self

    def is_still_on_login(self):
        return config.LOGIN_PATH in self.url()

    def is_logged_in(self):
        return self.LOGGED_IN_MARKER in self.body_text()

    # Đăng ký ---------------------------------------------------------------
    def open_register(self):
        self.path = config.REGISTER_PATH
        return self.open().wait_loaded()

    def register_form_ready(self):
        fields = [self.LAST_NAME, self.FIRST_NAME, self.REG_EMAIL, self.PHONE, self.REG_PASSWORD]
        return all(self.page.locator(field).count() > 0 for field in fields)

    def has_captcha(self):
        return self.page.locator(self.CAPTCHA).count() > 0
