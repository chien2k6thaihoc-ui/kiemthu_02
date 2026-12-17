"""Dữ liệu phục vụ kiểm thử (tách khỏi logic test)."""

# Từ khoá TÌM KIẾM: chỉ khẳng định trang trả về đúng tiêu đề và không lỗi 500.
# Số lượng kết quả thay đổi theo dữ liệu của shop nên không assert con số cứng.
SEARCH_KEYWORDS = [
    "giày",
    "giày da nam",
    "sandal",  # có thể không có kết quả -> vẫn hợp lệ
]

# Từ khoá chắc chắn không có sản phẩm nào (đã khảo sát: 0 kết quả).
SEARCH_NO_RESULT_KEYWORD = "abcxyz-qwerty-9999"

# Dữ liệu đặc biệt: kiểm tra website không bị vỡ giao diện hoặc chèn mã lạ.
SEARCH_SPECIAL_INPUTS = [
    "<script>alert('xss')</script>",
    "'; DROP TABLE products; --",
    "giày    da    nam",  # khoảng trắng dư
]

# Dữ liệu đăng nhập SAI - chỉ để kiểm tra giao diện, KHÔNG gửi nhiều lần
# (site có reCAPTCHA nên đăng nhập thật nằm ngoài phạm vi kiểm thử).
FAKE_LOGIN = {
    "email": "sinhvien.kiemthu.nhom2@example.com",
    "password": "MatKhauSai#123",
}

# Bộ lọc kích cỡ dùng cho test lọc sản phẩm.
FILTER_SIZE = "38"

# Số thẻ sản phẩm tối thiểu ở lần tải đầu của trang danh mục Giày da nam.
MIN_COLLECTION_CARDS = 10
