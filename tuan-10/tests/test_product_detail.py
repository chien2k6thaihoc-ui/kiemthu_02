"""PDP - Kiểm thử trang chi tiết sản phẩm: thông tin, chọn size, nút mua."""

import pytest

import config


@pytest.mark.regression
def test_pdp_01_name_and_price(product):
    """PDP-01: Trang chi tiết hiển thị đúng tên và giá của sản phẩm."""
    assert product.name() == config.PDP_NAME, f"Tên sai: {product.name()!r}"
    assert product.price() == config.PDP_PRICE, f"Giá sai: {product.price_text()!r}"


@pytest.mark.regression
def test_pdp_02_buttons_disabled_before_choosing_size(product):
    """PDP-02: Chưa chọn size thì nút mua bị khoá và hiện 'CHỌN SIZE'."""
    assert product.add_button_disabled(), "Nút thêm giỏ phải bị khoá khi chưa chọn size"
    assert "CHỌN SIZE" in product.add_button_text(), \
        f"Nhãn nút sai: {product.add_button_text()!r}"


@pytest.mark.regression
def test_pdp_03_buttons_enabled_after_choosing_size(product):
    """PDP-03: Chọn size xong thì nút mua mở khoá và đổi nhãn."""
    product.choose_size("38")
    assert not product.add_button_disabled(), "Chọn size rồi mà nút vẫn bị khoá"
    assert "GIỎ HÀNG" in product.add_button_text().upper(), \
        f"Nhãn nút chưa đổi: {product.add_button_text()!r}"


@pytest.mark.regression
def test_pdp_04_all_sizes_available(product):
    """PDP-04: Đủ 8 kích cỡ 37-44 cho sản phẩm được chọn làm mẫu."""
    assert product.size_labels() == config.PDP_SIZES, \
        f"Danh sách size lạ: {product.size_labels()}"


@pytest.mark.regression
def test_pdp_05_gallery_and_related_products(product):
    """PDP-05: Có ảnh sản phẩm hiển thị và có khối sản phẩm liên quan."""
    assert product.visible_image_count() >= 1, "Không có ảnh sản phẩm nào hiển thị"
    assert product.related_count() >= 1, "Thiếu khối sản phẩm liên quan"


@pytest.mark.regression
def test_pdp_06_variant_selector_matches_sizes(product):
    """PDP-06: Bộ chọn biến thể ẩn (form mua hàng) có đúng 8 biến thể size."""
    options = product.variant_options()
    assert len(options) == len(config.PDP_SIZES), f"Số biến thể lạ: {options}"
    assert all(size in " ".join(options) for size in config.PDP_SIZES), \
        f"Thiếu size trong biến thể: {options}"
