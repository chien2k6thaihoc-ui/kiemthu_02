"""RES - Kiểm thử giao diện theo kích thước màn hình (responsive)."""

import pytest

import config
from pages.collection_page import CollectionPage
from pages.home_page import HomePage
from pages.product_page import ProductPage


@pytest.mark.responsive
def test_res_01_mobile_home_no_overflow(mobile_page):
    """RES-01: Trang chủ trên điện thoại 390x844 không bị cuộn ngang."""
    home = HomePage(mobile_page).open().wait_loaded()
    assert home.no_horizontal_overflow(), "Trang chủ bị tràn ngang trên mobile"


@pytest.mark.responsive
def test_res_02_mobile_menu_opens(mobile_page):
    """RES-02: Nút hamburger mở menu và menu có đủ các mục chính."""
    home = HomePage(mobile_page).open().wait_loaded()
    assert home.first_visible(home.MOBILE_MENU_BUTTON).is_visible(), "Thiếu nút menu mobile"
    home.open_mobile_menu()
    assert home.mobile_menu_is_open(), "Bấm hamburger nhưng menu không mở"
    items = home.mobile_menu_items()
    assert len(items) >= 5, f"Menu mobile quá ít mục: {items}"
    assert any("GIÀY" in item.upper() for item in items), f"Menu thiếu mục Giày: {items}"


@pytest.mark.responsive
def test_res_03_mobile_collection_no_overflow(mobile_page):
    """RES-03: Trang danh mục trên điện thoại không bị tràn ngang."""
    collection = CollectionPage(mobile_page).open().wait_loaded()
    assert collection.page.evaluate(
        "() => document.documentElement.scrollWidth <= window.innerWidth + 1"
    ), "Trang danh mục bị tràn ngang trên mobile"
    assert collection.card_count() >= 1, "Không có sản phẩm trên giao diện mobile"


@pytest.mark.responsive
def test_res_04_tablet_product_detail_usable(tablet_page):
    """RES-04: Trang chi tiết sản phẩm trên máy tính bảng vẫn hiển thị tên và nút mua."""
    product = ProductPage(tablet_page).open().wait_loaded()
    assert product.name() == config.PDP_NAME, f"Tên sản phẩm sai: {product.name()!r}"
    assert product.add_button().is_visible(), "Nút thêm giỏ không hiển thị trên tablet"
