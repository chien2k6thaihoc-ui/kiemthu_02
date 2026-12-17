"""BUG - Ghi nhận lỗi ĐÃ BIẾT của website bằng xfail (không che giấu, không giả PASS).

Dùng `xfail(strict=True)`:
- Test FAIL  -> báo XFAIL  : lỗi vẫn còn (đúng như tài liệu mô tả).
- Test PASS  -> báo XPASS kèm lỗi: nghĩa là website đã sửa, cần cập nhật lại tài liệu.

Chi tiết lỗi nằm trong `testcases.md` (mục BUG-01, BUG-02).
"""

import pytest

from pages.home_page import HomePage
from pages.product_page import ProductPage


@pytest.mark.known_bug
@pytest.mark.regression
@pytest.mark.xfail(strict=True, reason="BUG-01: ô tìm kiếm trên header không mở được trên desktop")
def test_bug_01_search_drawer_should_open(page):
    """BUG-01: Bấm icon tìm kiếm phải mở khung tìm kiếm (thực tế khung vẫn bị khoá)."""
    home = HomePage(page).open().wait_loaded()
    home.open_search_drawer()
    state = home.search_drawer_state()
    assert state is not None, "Không tìm thấy khung tìm kiếm #search-drawer"
    assert not state["inert"], "Khung tìm kiếm vẫn bị khoá (inert) sau khi bấm icon"
    assert state["in_viewport"], f"Khung tìm kiếm nằm ngoài màn hình (x={state['x']})"


@pytest.mark.known_bug
@pytest.mark.regression
@pytest.mark.xfail(strict=True, reason="BUG-02: nút THÊM VÀO GIỎ HÀNG không thêm được sản phẩm")
def test_bug_02_add_to_cart_button_should_work(page):
    """BUG-02: Bấm nút thêm giỏ phải thấy thông báo thành công và giỏ có hàng."""
    product = ProductPage(page).open().wait_loaded()
    product.choose_size("38")
    product.click_add_to_cart()
    assert product.success_modal_visible(), "Không hiện thông báo thêm vào giỏ thành công"


@pytest.mark.known_bug
@pytest.mark.regression
@pytest.mark.xfail(strict=True, reason="BUG-03: nút 'back to top' không cuộn trang về đầu")
def test_bug_03_back_to_top_should_scroll(home):
    """BUG-03: Bấm 'back to top' phải đưa trang về đầu (thực tế trang đứng yên).

    Nút còn bị theme đặt ngoài mép phải màn hình (right: -80px) nên người dùng
    khó bấm; handler click cũng không cuộn trang (kiểm tra bằng click DOM).
    """
    home.scroll_to_bottom()
    before = home.page.evaluate("() => window.scrollY")
    button = home.page.locator(home.BACK_TO_TOP)
    assert button.count() > 0, "Không có nút back to top"
    button.first.evaluate("el => el.click()")
    home.page.wait_for_timeout(3000)
    after = home.page.evaluate("() => window.scrollY")
    assert after < 100, f"Vị trí cuộn không đổi sau khi bấm: {before} -> {after}"
