"""Fixtures dùng chung cho toàn bộ bộ test website Mulgati.

- Ép headless + viewport + user-agent cho mọi test.
- Fixture theo trang (`home`, `collection`, `product`, `cart`) cho test ngắn, dễ đọc.
- Fixture `site_alive` tự SKIP (không PASS giả) khi không truy cập được website.
"""

import pytest

import config
from utils import site_status


# --- Trình duyệt -----------------------------------------------------------
@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """Ép headless theo config để chạy được trên CI."""
    return {**browser_type_launch_args, "headless": config.HEADLESS}


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": config.VIEWPORT_DESKTOP,
        "locale": config.LOCALE,
        "user_agent": config.USER_AGENT,
        "ignore_https_errors": True,
    }


@pytest.fixture()
def page(page):
    """Áp timeout mặc định cho mọi locator/thao tác."""
    page.set_default_timeout(config.DEFAULT_TIMEOUT)
    page.set_default_navigation_timeout(config.NAV_TIMEOUT)
    return page


@pytest.fixture(scope="session", autouse=True)
def site_alive():
    """Chặn đầu: nếu website không truy cập được thì SKIP cả bộ test."""
    status, body = site_status()
    blocked = "Just a moment" in body or "cf-challenge" in body
    if status != 200 or blocked:
        pytest.skip(
            f"Không truy cập được {config.BASE_URL} (HTTP {status}"
            f"{', bị chặn bởi lớp bảo vệ' if blocked else ''}). "
            "Đây là lỗi môi trường nên bộ test dừng, không báo PASS giả.",
            allow_module_level=True,
        )
    return True


# --- Fixture theo trang ----------------------------------------------------
@pytest.fixture()
def home(page):
    from pages.home_page import HomePage

    return HomePage(page).open().wait_loaded()


@pytest.fixture()
def collection(page):
    from pages.collection_page import CollectionPage

    return CollectionPage(page).open().wait_loaded()


@pytest.fixture()
def product(page):
    from pages.product_page import ProductPage

    return ProductPage(page).open().wait_loaded()


@pytest.fixture()
def cart(page):
    from pages.cart_page import CartPage

    return CartPage(page).goto_cart()


@pytest.fixture()
def account(page):
    from pages.account_page import AccountPage

    return AccountPage(page).open().wait_loaded()


# --- Viewport khác (responsive) -------------------------------------------
def _new_page(browser, viewport, user_agent, mobile=False):
    context = browser.new_context(
        viewport=viewport,
        locale=config.LOCALE,
        user_agent=user_agent,
        is_mobile=mobile,
        has_touch=mobile,
    )
    page = context.new_page()
    page.set_default_timeout(config.DEFAULT_TIMEOUT)
    page.set_default_navigation_timeout(config.NAV_TIMEOUT)
    return context, page


@pytest.fixture()
def mobile_page(browser):
    """Tab riêng với khung nhìn điện thoại 390x844."""
    context, page = _new_page(
        browser,
        config.VIEWPORT_MOBILE,
        "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
        "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1",
        mobile=True,
    )
    yield page
    context.close()


@pytest.fixture()
def tablet_page(browser):
    """Tab riêng với khung nhìn máy tính bảng 820x1180."""
    context, page = _new_page(browser, config.VIEWPORT_TABLET, config.USER_AGENT)
    yield page
    context.close()
