"""CAR - Kiểm thử giỏ hàng: trạng thái rỗng, thêm hàng, đổi số lượng, xoá hàng.

Lưu ý an toàn: chỉ thao tác trên giỏ hàng của phiên trình duyệt do test tạo ra,
không đặt hàng, không thanh toán, cuối mỗi test xoá sạch sản phẩm.
"""

import pytest

import config
from pages.cart_page import CartPage
from pages.product_page import ProductPage


@pytest.mark.regression
def test_car_01_empty_cart_state(cart):
    """CAR-01: Giỏ hàng rỗng hiển thị thông báo và tổng tiền 0."""
    assert cart.is_empty(), "Giỏ hàng mới không ở trạng thái rỗng"
    assert cart.total_amount() == 0, f"Tổng tiền phải 0, nhận {cart.total_amount()}"


@pytest.mark.regression
def test_car_02_add_product_appears_in_cart(page):
    """CAR-02: Thêm sản phẩm vào giỏ thành công thì thấy đúng sản phẩm và đúng giá."""
    product = ProductPage(page).open().wait_loaded()
    expected_price = product.price()
    product.add_via_form(variant_index=1)

    cart = CartPage(page)
    assert cart.url().endswith("/cart"), f"Sau khi thêm hàng không ở trang giỏ: {cart.url()}"
    assert not cart.is_empty(), "Thêm hàng nhưng giỏ vẫn rỗng"
    assert config.PDP_NAME in cart.line_text(), \
        f"Giỏ hàng không có sản phẩm mong đợi. Nội dung: {cart.line_text()[:200]!r}"
    assert cart.total_amount() == expected_price, \
        f"Tổng tiền sai: {cart.total_amount()} (mong đợi {expected_price})"
    cart.remove_all_items()


@pytest.mark.regression
def test_car_03_increase_quantity_doubles_total(page):
    """CAR-03: Tăng số lượng từ 1 lên 2 thì tổng tiền tăng gấp đôi."""
    product = ProductPage(page).open().wait_loaded()
    unit_price = product.price()
    product.add_via_form(variant_index=1)

    cart = CartPage(page)
    assert cart.quantity() == "1", f"Số lượng ban đầu phải là 1, nhận {cart.quantity()}"
    cart.set_quantity_via_plus(1)
    assert cart.quantity() == "2", f"Sau khi bấm +, số lượng là {cart.quantity()}"
    assert cart.total_amount() == unit_price * 2, \
        f"Tổng tiền phải {unit_price * 2}, nhận {cart.total_amount()}"
    cart.remove_all_items()


@pytest.mark.regression
def test_car_04_remove_item_empties_cart(page):
    """CAR-04: Xoá sản phẩm khỏi giỏ thì giỏ trở về trạng thái rỗng."""
    product = ProductPage(page).open().wait_loaded()
    product.add_via_form(variant_index=1)

    cart = CartPage(page)
    assert not cart.is_empty(), "Chưa có hàng để xoá"
    cart.remove_first_item()
    assert cart.is_empty(), "Xoá hàng nhưng giỏ chưa rỗng"
    assert cart.total_amount() == 0, f"Tổng tiền sau khi xoá: {cart.total_amount()}"


@pytest.mark.regression
def test_car_05_checkout_button_present_but_not_used(cart):
    """CAR-05: Nút THANH TOÁN có hiển thị nhưng KHÔNG bấm (tạo đơn thật - ngoài phạm vi)."""
    assert cart.checkout_button_visible(), "Thiếu nút THANH TOÁN"
    # Ghi chú: bấm nút này sẽ mở trang đặt hàng thật nên bộ test cố ý dừng ở đây.
