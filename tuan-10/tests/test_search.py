"""SEA - Kiểm thử chức năng tìm kiếm sản phẩm (dương bản, âm bản, dữ liệu đặc biệt)."""

import pytest

from data.testdata import SEARCH_KEYWORDS, SEARCH_NO_RESULT_KEYWORD, SEARCH_SPECIAL_INPUTS
from pages.search_page import SearchPage
from utils import http_status


@pytest.mark.regression
def test_sea_01_keyword_has_results(page):
    """SEA-01: Từ khoá 'giày' phải trả về ít nhất một sản phẩm."""
    search = SearchPage(page).open_keyword("giày")
    assert search.result_count() > 0, "Tìm 'giày' nhưng không có sản phẩm nào"
    assert not search.has_no_result_message(), "Có sản phẩm nhưng vẫn hiện thông báo không tìm thấy"


@pytest.mark.regression
def test_sea_02_result_page_title_contains_keyword(page):
    """SEA-02: Tiêu đề trang kết quả phải chứa từ khoá đã tìm."""
    search = SearchPage(page).open_keyword("giày")
    assert search.title_contains("giày"), f"Tiêu đề không chứa từ khoá: {search.title()!r}"


@pytest.mark.regression
def test_sea_03_no_result_shows_message(page):
    """SEA-03: Từ khoá không tồn tại phải hiện thông báo 'Không tìm thấy'."""
    search = SearchPage(page).open_keyword(SEARCH_NO_RESULT_KEYWORD)
    assert search.has_no_result_message(), "Không có thông báo khi tìm từ khoá vô nghĩa"
    assert search.result_count() == 0, "Từ khoá vô nghĩa lại trả về sản phẩm"


@pytest.mark.regression
@pytest.mark.parametrize("keyword", SEARCH_KEYWORDS)
def test_sea_04_data_driven_search(page, keyword):
    """SEA-04 (data-driven): nhiều từ khoá khác nhau đều mở được trang kết quả."""
    search = SearchPage(page).open_keyword(keyword)
    assert search.title_contains(keyword), f"Tiêu đề không chứa '{keyword}': {search.title()!r}"


@pytest.mark.regression
@pytest.mark.parametrize("payload", SEARCH_SPECIAL_INPUTS)
def test_sea_05_special_characters_are_safe(page, payload):
    """SEA-05: Dữ liệu đặc biệt (thẻ script, SQL, khoảng trắng dư) không làm vỡ trang."""
    dialogs = []
    page.on("dialog", lambda dialog: (dialogs.append(dialog.message), dialog.dismiss()))
    search = SearchPage(page).open_keyword(payload)
    assert page.url.startswith("https://www.mulgati.com"), f"Bị chuyển hướng lạ: {page.url}"
    assert search.title(), "Trang kết quả trắng tiêu đề"
    assert not dialogs, f"Website chèn/ chạy mã lạ: {dialogs}"


@pytest.mark.regression
def test_sea_06_empty_keyword_does_not_crash():
    """SEA-06 (biên): q rỗng vẫn trả về trang hợp lệ, không lỗi máy chủ."""
    status = http_status("/search?type=product&q=")
    assert status == 200, f"Tìm với từ khoá rỗng trả về HTTP {status}"
