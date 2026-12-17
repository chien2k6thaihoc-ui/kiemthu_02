"""ACC - Kiểm thử giao diện tài khoản (đăng nhập / đăng ký).

KHÔNG gửi thông tin đăng nhập thật và KHÔNG bấm đăng ký: website có reCAPTCHA v3
và việc tạo tài khoản thật nằm ngoài phạm vi được phép.
"""

import pytest

import config
from data.testdata import FAKE_LOGIN


@pytest.mark.regression
def test_acc_01_login_form_ready(account):
    """ACC-01: Trang đăng nhập có đủ ô email, mật khẩu và nút Đăng nhập."""
    assert account.email_field_visible(), "Thiếu ô email"
    assert account.password_is_masked(), "Ô mật khẩu không bị che (type != password)"
    assert account.sign_in_button_visible(), "Thiếu nút Đăng nhập"


@pytest.mark.regression
def test_acc_02_login_field_accepts_typed_text(account):
    """ACC-02: Ô nhập nhận dữ liệu và giữ đúng giá trị đã gõ (kiểm thử dữ liệu đầu vào)."""
    account.first_visible(account.EMAIL).fill(FAKE_LOGIN["email"])
    account.first_visible(account.PASSWORD).fill(FAKE_LOGIN["password"])
    assert account.first_visible(account.EMAIL).input_value() == FAKE_LOGIN["email"]
    assert account.first_visible(account.PASSWORD).input_value() == FAKE_LOGIN["password"]


@pytest.mark.regression
def test_acc_03_register_form_ready(account):
    """ACC-03: Trang đăng ký có đủ 5 trường bắt buộc và có reCAPTCHA (không submit)."""
    account.open_register()
    assert account.register_form_ready(), "Trang đăng ký thiếu trường bắt buộc"
    assert account.has_captcha(), "Không thấy reCAPTCHA - cấu hình có thể đã đổi"


@pytest.mark.regression
def test_acc_04_account_requires_login(page):
    """ACC-04: Vào /account khi chưa đăng nhập phải bị đưa về trang đăng nhập."""
    page.goto(config.BASE_URL + config.ACCOUNT_PATH,
              wait_until="domcontentloaded", timeout=config.NAV_TIMEOUT)
    page.wait_for_timeout(1500)
    assert config.LOGIN_PATH in page.url, f"Không bị chuyển về đăng nhập: {page.url}"
