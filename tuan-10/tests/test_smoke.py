"""SMK - Bộ test hồi quy nhanh (smoke).

Mục tiêu: chỉ cần ~1-2 phút để biết website còn sống và các khối chính còn render.
Đây là bộ chạy tự động trên GitHub Actions mỗi khi push / pull request.
"""

import pytest

import config
from pages.cart_page import CartPage
from pages.collection_page import CollectionPage
from pages.home_page import HomePage
from pages.product_page import ProductPage
from utils import parse_vnd


@pytest.mark.smoke
def test_smk_01_home_loads(home):
    """SMK-01: Trang chủ mở được, tiêu đề đúng thương hiệu."""
    assert config.TITLE_KEYWORD in home.title(), f"Tiêu đề lạ: {home.title()}"


@pytest.mark.smoke
def test_smk_02_home_header_ready(home):
    """SMK-02: Header hiển thị logo và có menu điều hướng."""
    assert home.logo_is_visible(), "Không thấy logo ở header"
    assert len(home.menu_hrefs()) >= 5, "Menu chính quá ít link"


@pytest.mark.smoke
def test_smk_03_collection_renders(collection):
    """SMK-03: Trang danh mục Giày da nam render được thẻ sản phẩm."""
    assert collection.card_count() >= 1, "Trang danh mục không có sản phẩm nào"


@pytest.mark.smoke
def test_smk_04_product_detail_renders(product):
    """SMK-04: Trang chi tiết sản phẩm có tên và giá hợp lệ."""
    assert product.name(), "Không đọc được tên sản phẩm"
    assert product.price() > 0, f"Giá không hợp lệ: {product.price_text()!r}"


@pytest.mark.smoke
def test_smk_05_cart_page_renders(page):
    """SMK-05: Trang giỏ hàng mở được và hiển thị đúng trạng thái ban đầu."""
    cart = CartPage(page).goto_cart()
    assert config.TITLE_KEYWORD in cart.title(), f"Tiêu đề lạ: {cart.title()}"
    assert cart.is_empty(), "Giỏ hàng mới không trống"
    assert cart.total_amount() == 0, f"Tổng tiền ban đầu phải là 0, nhận {cart.total_amount()}"
    assert cart.checkout_button_visible(), "Thiếu nút THANH TOÁN trong giỏ hàng"
