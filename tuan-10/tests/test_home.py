"""HOME - Kiểm thử trang chủ và hệ thống liên kết điều hướng."""

import pytest

import config
from utils import http_status


@pytest.mark.regression
def test_home_01_menu_links_alive():
    """HOME-01: Toàn bộ link menu chính trả về HTTP 200 (không có link chết)."""
    broken = {path: status for path in config.MENU_PATHS
              if (status := http_status(path)) != 200}
    assert not broken, f"Các link menu bị lỗi: {broken}"


@pytest.mark.regression
def test_home_02_footer_links_alive():
    """HOME-02: Link chân trang (chính sách, hướng dẫn) không bị 404."""
    broken = {path: status for path in config.FOOTER_PATHS
              if (status := http_status(path)) != 200}
    assert not broken, f"Các link chân trang bị lỗi: {broken}"


@pytest.mark.regression
def test_home_03_missing_page_returns_404():
    """HOME-03: Đường dẫn không tồn tại phải trả 404 (kiểm thử âm bản)."""
    assert http_status(config.NOT_FOUND_PATH) == 404, "Trang không tồn tại lại trả về 200"


@pytest.mark.regression
def test_home_04_no_horizontal_scroll(home):
    """HOME-04: Trang chủ trên desktop không bị cuộn ngang."""
    assert home.no_horizontal_overflow(), "Trang chủ bị tràn ngang ở 1440px"


@pytest.mark.regression
def test_home_05_logo_link_returns_home(collection):
    """HOME-05: Bấm logo ở header từ trang danh mục phải quay về trang chủ."""
    collection.first_visible("header a[href='/']").click()
    collection.page.wait_for_load_state("domcontentloaded", timeout=config.NAV_TIMEOUT)
    collection.page.wait_for_timeout(800)
    assert collection.url().rstrip("/") == config.BASE_URL, \
        f"Bấm logo nhưng không về trang chủ: {collection.url()}"
