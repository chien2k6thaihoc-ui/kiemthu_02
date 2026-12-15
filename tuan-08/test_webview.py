r"""
BÀI KIỂM THỬ TUẦN 08 — CHỨC NĂNG 3: TRANG WEB TRONG ỨNG DỤNG (WEBVIEW) — SWAG LABS ANDROID

Yêu cầu tuần 08 (Team A4):
1. Viết 2–3 bài kiểm thử cho chức năng 3 (WebView).
2. Phải có ít nhất 1 trường hợp sai hoặc thao tác huỷ bỏ (Negative / Cancel flow).
3. TUYỆT ĐỐI KHÔNG dùng time.sleep, chỉ dùng chờ tường minh (WebDriverWait).
4. Chú thích tiếng Việt giải thích từng bước.

Luồng thao tác thật của ứng dụng (đã đọc trong mã nguồn APK 2.7.1):
- Đăng nhập -> màn hình PRODUCTS -> bấm menu (test-Menu) -> mục WEBVIEW.
- Ô nhập URL có accessibility id: "test-enter a https url here..."
- Bấm nút "GO TO SITE" (accessibility id: test-GO TO SITE).
- Ứng dụng tự thêm "https://" nếu thiếu, rồi kiểm tra bằng biểu thức chính quy
  ^((https):\/\/www.)+... nên địa chỉ BẮT BUỘC phải có "www." -> đây chính là
  chỗ dễ phát sinh lỗi khi người dùng nhập một URL hợp lệ nhưng không có "www.".
"""

import json
import os
import subprocess
import urllib.request

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# ---------------------------------------------------------------------------
# CẤU HÌNH KẾT NỐI VÀ HẰNG SỐ
# ---------------------------------------------------------------------------
APPIUM_SERVER = "http://127.0.0.1:4723"
DEVICE_NAME = "ATLSVB4103012319"
APP_PACKAGE = "com.swaglabsmobileapp"
APP_ACTIVITY = "com.swaglabsmobileapp.MainActivity"
WAIT_TIMEOUT = 20

VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"

# Trang web dùng để kiểm tra: trang tĩnh, nhẹ, nội dung ổn định "Example Domain"
WEB_URL = "https://www.example.com"
WEB_URL_TEXT = "Example Domain"

EVIDENCE_DIR = os.path.join(os.path.dirname(__file__), "anh")
os.makedirs(EVIDENCE_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# LOCATORS (đọc từ mã nguồn APK + xác minh trên thiết bị thật)
# ---------------------------------------------------------------------------
LOC_USERNAME = "test-Username"
LOC_PASSWORD = "test-Password"
LOC_LOGIN_BTN = "test-LOGIN"
LOC_PRODUCTS_TITLE = "//*[@text='PRODUCTS']"
LOC_MENU_BTN = "test-Menu"
LOC_MENU_WEBVIEW = "test-WEBVIEW"
LOC_URL_INPUT = "test-enter a https url here..."
LOC_GO_BTN = "test-GO TO SITE"
# Thông báo lỗi hiển thị khi URL không đúng định dạng (text trên màn hình)
LOC_URL_ERROR = "//*[@text='Please provide a correct https url']"
# Phần tử WebView gốc của Android, dùng để biết trang web đã được nạp
LOC_ANDROID_WEBVIEW = "//android.webkit.WebView"


@pytest.fixture(autouse=True)
def clean_app_environment():
    """Xoá trạng thái ứng dụng trước/sau mỗi bài để các ca kiểm thử độc lập."""
    subprocess.run(["adb", "shell", "pm", "clear", APP_PACKAGE], check=True, capture_output=True)
    yield
    subprocess.run(["adb", "shell", "pm", "clear", APP_PACKAGE], capture_output=True)


def create_driver():
    """Mở phiên Appium mới tới Swag Labs trên thiết bị thật."""
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = DEVICE_NAME
    options.app_package = APP_PACKAGE
    options.app_activity = APP_ACTIVITY
    options.no_reset = True
    return webdriver.Remote(APPIUM_SERVER, options=options)


def perform_login(driver, wait):
    """Đăng nhập bằng standard_user/secret_sauce và chờ màn hình PRODUCTS."""
    user_input = wait.until(EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, LOC_USERNAME)))
    user_input.clear()
    user_input.send_keys(VALID_USERNAME)

    pwd_input = wait.until(EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, LOC_PASSWORD)))
    pwd_input.clear()
    pwd_input.send_keys(VALID_PASSWORD)

    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, LOC_LOGIN_BTN))).click()
    return wait.until(EC.visibility_of_element_located((AppiumBy.XPATH, LOC_PRODUCTS_TITLE)))


def open_webview_form(driver, wait):
    """Đăng nhập -> mở menu -> chọn WEBVIEW -> chờ ô nhập URL hiện ra."""
    perform_login(driver, wait)
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, LOC_MENU_BTN))).click()
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, LOC_MENU_WEBVIEW))).click()
    return wait.until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, LOC_URL_INPUT))
    )


def submit_url(driver, wait, url):
    """Nhập URL và bấm GO TO SITE (chờ tường minh, không dùng time.sleep)."""
    url_input = wait.until(EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, LOC_URL_INPUT)))
    url_input.clear()
    url_input.send_keys(url)
    wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, LOC_GO_BTN))).click()


def read_webview_pages(driver, wait):
    """
    Đọc danh sách trang web đang mở trong WebView của ứng dụng.

    Cách làm (không cần chromedriver): bật cầu nối ADB tới cổng DevTools của
    WebView (webview_devtools_remote_<pid>) rồi đọc /json/list, lấy tiêu đề và
    địa chỉ của trang. Trả về list các cặp (title, url).
    """
    # Chờ phần tử WebView gốc của Android xuất hiện = ứng dụng đã chuyển sang màn hình web
    wait.until(EC.presence_of_element_located((AppiumBy.XPATH, LOC_ANDROID_WEBVIEW)))

    pid = subprocess.run(
        ["adb", "shell", "pidof", APP_PACKAGE], capture_output=True, text=True, check=True
    ).stdout.strip()
    subprocess.run(
        ["adb", "forward", "tcp:9222", f"localabstract:webview_devtools_remote_{pid}"],
        capture_output=True, check=True,
    )
    try:
        # Chờ tới khi trang nạp xong (tiêu đề khác rỗng), không dùng time.sleep
        def pages_ready(_):
            with urllib.request.urlopen("http://127.0.0.1:9222/json/list", timeout=5) as resp:
                data = json.loads(resp.read())
            return [(p.get("title", ""), p.get("url", "")) for p in data if p.get("type") == "page" and p.get("title")]

        return WebDriverWait(driver, WAIT_TIMEOUT).until(pages_ready)
    finally:
        subprocess.run(["adb", "forward", "--remove", "tcp:9222"], capture_output=True)


# ---------------------------------------------------------------------------
# TC-08-01: Mở trang web thành công trong WebView
# ---------------------------------------------------------------------------
def test_open_webview_success():
    """
    TC-08-01: Đăng nhập -> menu -> WEBVIEW -> nhập https://www.example.com -> GO TO SITE
    -> trang web phải được nạp và hiển thị đúng nội dung "Example Domain".
    """
    driver = create_driver()
    try:
        wait = WebDriverWait(driver, WAIT_TIMEOUT)
        open_webview_form(driver, wait)

        submit_url(driver, wait, WEB_URL)

        # Kiểm tra: trang web đã được nạp và đúng địa chỉ
        pages = read_webview_pages(driver, wait)
        titles = [p[0] for p in pages]
        urls = [p[1] for p in pages]
        assert any(WEB_URL_TEXT in t for t in titles), f"Trang web không hiển thị '{WEB_URL_TEXT}'. Tiêu đề: {titles}"
        assert any("example.com" in u for u in urls), f"WebView không mở đúng địa chỉ {WEB_URL}. Đang mở: {urls}"

        driver.save_screenshot(os.path.join(EVIDENCE_DIR, "tc01_mo_webview_thanh_cong.png"))
    finally:
        driver.quit()


# ---------------------------------------------------------------------------
# TC-08-02: Trường hợp sai - URL không đúng định dạng
# ---------------------------------------------------------------------------
def test_open_webview_invalid_url_shows_error():
    """
    TC-08-02 (Negative): nhập chuỗi không phải URL hợp lệ ("abc") rồi bấm GO TO SITE.
    Kỳ vọng: ứng dụng báo lỗi "Please provide a correct https url" và vẫn ở màn hình
    nhập URL (không mở trang web).
    """
    driver = create_driver()
    try:
        wait = WebDriverWait(driver, WAIT_TIMEOUT)
        open_webview_form(driver, wait)

        submit_url(driver, wait, "abc")

        error = wait.until(EC.visibility_of_element_located((AppiumBy.XPATH, LOC_URL_ERROR)))
        assert error.is_displayed(), "Không thấy thông báo lỗi khi nhập URL sai"

        # Vẫn phải ở màn hình nhập URL, chưa mở trang web nào
        assert driver.find_element(AppiumBy.ACCESSIBILITY_ID, LOC_URL_INPUT).is_displayed(), \
            "Màn hình nhập URL đã biến mất dù URL không hợp lệ"

        driver.save_screenshot(os.path.join(EVIDENCE_DIR, "tc02_url_sai_bao_loi.png"))
    finally:
        driver.quit()


# ---------------------------------------------------------------------------
# TC-08-03: Thao tác huỷ bỏ (Cancel flow) - quay lại danh sách sản phẩm
# ---------------------------------------------------------------------------
def test_cancel_webview_returns_to_products():
    """
    TC-08-03 (Cancel): mở màn hình nhập URL của WEBVIEW rồi bấm nút Back của máy.
    Kỳ vọng: quay về màn hình PRODUCTS, phiên đăng nhập vẫn còn.
    """
    driver = create_driver()
    try:
        wait = WebDriverWait(driver, WAIT_TIMEOUT)
        open_webview_form(driver, wait)

        driver.back()

        products_title = wait.until(EC.visibility_of_element_located((AppiumBy.XPATH, LOC_PRODUCTS_TITLE)))
        assert products_title.is_displayed(), "Bấm Back nhưng không quay về màn hình PRODUCTS"

        driver.save_screenshot(os.path.join(EVIDENCE_DIR, "tc03_huy_quay_ve_products.png"))
    finally:
        driver.quit()
