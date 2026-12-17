"""Cấu hình chung cho bộ kiểm thử tự động website Mulgati (https://www.mulgati.com)."""

import os

# --- Địa chỉ website -------------------------------------------------------
# Có thể đổi bằng biến môi trường MULGATI_BASE_URL (dùng khi chạy trên CI).
BASE_URL = os.getenv("MULGATI_BASE_URL", "https://www.mulgati.com").rstrip("/")

# --- Trình duyệt -----------------------------------------------------------
# MULGATI_HEADLESS=0 để nhìn thấy trình duyệt khi debug trên máy cá nhân.
HEADLESS = os.getenv("MULGATI_HEADLESS", "1") != "0"

DEFAULT_TIMEOUT = 20_000  # ms - thời gian chờ mặc định cho mỗi locator
NAV_TIMEOUT = 45_000      # ms - site khá chậm nên chờ điều hướng lâu hơn

VIEWPORT_DESKTOP = {"width": 1440, "height": 900}
VIEWPORT_TABLET = {"width": 820, "height": 1180}
VIEWPORT_MOBILE = {"width": 390, "height": 844}

# Mulgati dùng Haravan + Cloudflare: UA giả lập Chrome thật cho ổn định.
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
LOCALE = "vi-VN"

# --- Đường dẫn các trang dùng trong test -----------------------------------
HOME_PATH = "/"
CART_PATH = "/cart"
LOGIN_PATH = "/account/login"
REGISTER_PATH = "/account/register"
ACCOUNT_PATH = "/account"
COLLECTION_PATH = "/collections/giay-da-nam"
SEARCH_URL = "/search?type=product&q={keyword}"
NOT_FOUND_PATH = "/pages/dang-nhap"

# Trang chi tiết sản phẩm cố định dùng cho test (sản phẩm có đủ 8 size 37-44).
PDP_PATH = "/products/giay-mules-mulgati-muml1136-01"
PDP_NAME = "Giày Mules Mulgati MUML1136-01"
PDP_PRICE = 4_490_000
PDP_SIZES = ["37", "38", "39", "40", "41", "42", "43", "44"]

# Link menu chính trên header - dùng cho test "link điều hướng không chết".
MENU_PATHS = [
    "/collections/san-pham-moi",
    "/collections/dang-khuyen-mai",
    "/collections/giay-da-nam",
    "/collections/dep-da-nam",
    "/collections/phu-kien",
    "/collections/bo-suu-tap",
    "/blogs/all",
    "/pages/ve-chung-toi",
    "/pages/tim-don-hang",
    "/pages/he-thong-cua-hang-moi",
]

# Link chân trang (footer) - sample để kiểm tra link nội bộ.
FOOTER_PATHS = [
    "/pages/phuong-thuc-thanh-toan",
    "/pages/huong-dan-chon-size-giay-chuan",
    "/pages/cau-hoi-thuong-gap",
    "/pages/gioi-thieu",
    "/pages/tra-hang-hoan-tien",
]

TITLE_KEYWORD = "Mulgati"
