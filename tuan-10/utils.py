"""Hàm tiện ích dùng chung: đọc giá VND, chờ phần tử, kiểm tra môi trường."""

import re
import urllib.error
import urllib.request

import config


def parse_vnd(text):
    """Chuyển chuỗi giá của website thành số nguyên. '4,490,000₫' -> 4490000."""
    digits = re.sub(r"[^\d]", "", text or "")
    return int(digits) if digits else 0


def format_vnd(amount):
    """4490000 -> '4,490,000' (dùng khi so sánh với chuỗi hiển thị)."""
    return f"{amount:,}".replace(",", ",")


def normalize(text):
    """Gộp khoảng trắng để so sánh chuỗi hiển thị dễ hơn."""
    return re.sub(r"\s+", " ", text or "").strip()


def site_status(timeout=30):
    """Trả về (status_code, body) của trang chủ, dùng để phát hiện bị chặn."""
    request = urllib.request.Request(
        config.BASE_URL + config.HOME_PATH,
        headers={"User-Agent": config.USER_AGENT, "Accept-Language": "vi-VN,vi;q=0.9"},
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, response.read(4000).decode("utf-8", "ignore")
    except urllib.error.HTTPError as exc:
        return exc.code, ""
    except Exception:
        return 0, ""


def http_status(path, timeout=30):
    """Lấy mã HTTP của một đường dẫn (dùng cho test link chết)."""
    request = urllib.request.Request(
        config.BASE_URL + path,
        headers={"User-Agent": config.USER_AGENT},
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status
    except urllib.error.HTTPError as exc:
        return exc.code
    except Exception:
        return 0
