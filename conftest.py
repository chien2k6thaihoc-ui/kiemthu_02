"""Fixture chung cho toàn bộ repo kiểm thử Appium.

Vấn đề đã gặp: khi màn hình điện thoại tắt (dozing) hoặc còn màn hình khoá,
UiAutomator2 không thấy phần tử nào nên kiểm thử fail hàng loạt
(NoSuchElementException / StaleElementReferenceException).

Fixture dưới đây:
- đặt thời gian tắt màn hình lên 30 phút và bật "luôn sáng khi cắm sạc" trước khi chạy,
- đánh thức + mở khoá màn hình trước mỗi test (mỗi test là một Appium session mới),
- khôi phục các cài đặt của điện thoại sau khi chạy xong.
"""

import subprocess

import pytest

SCREEN_OFF_TIMEOUT_RUNNING = "1800000"  # 30 phút


def _adb(*args):
    """Chạy một lệnh adb, trả về stdout (rỗng nếu lỗi)."""
    try:
        result = subprocess.run(
            ["adb", *args], capture_output=True, text=True, timeout=30
        )
        return result.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def wake_device():
    """Đánh thức màn hình và bỏ màn hình khoá (không làm gì nếu đang sáng)."""
    _adb("shell", "input", "keyevent", "224")  # KEYCODE_WAKEUP
    _adb("shell", "wm", "dismiss-keyguard")


@pytest.fixture(scope="session", autouse=True)
def keep_device_awake():
    """Giữ điện thoại thức trong suốt phiên chạy kiểm thử."""
    screen_off_timeout_old = _adb("shell", "settings", "get", "system", "screen_off_timeout")
    _adb("shell", "settings", "put", "system", "screen_off_timeout", SCREEN_OFF_TIMEOUT_RUNNING)
    _adb("shell", "svc", "power", "stayon", "usb")  # luôn sáng khi cắm sạc USB
    wake_device()
    yield
    _adb("shell", "svc", "power", "stayon", "false")
    if screen_off_timeout_old:
        _adb("shell", "settings", "put", "system", "screen_off_timeout", screen_off_timeout_old)


@pytest.fixture(autouse=True)
def awake_before_each_test():
    """Mỗi test mở Appium session riêng nên phải đánh thức lại màn hình."""
    wake_device()
    yield
