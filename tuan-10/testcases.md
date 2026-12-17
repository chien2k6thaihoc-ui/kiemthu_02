# Danh sách Test Case – Automation Testing website Mulgati (Tuần 10)

**Đối tượng kiểm thử:** https://www.mulgati.com/ (website thật, không có mã nguồn, không có tài khoản test)
**Công nghệ:** Python 3.14 + pytest 9.1 + Playwright 1.66 (Chromium) + pytest-playwright + pytest-html
**Môi trường chạy thật:** Windows 11, Chromium headless 1440×900 (desktop) / 390×844 (mobile) / 820×1180 (tablet)
**Kết quả lần chạy cuối:** `46 passed, 3 xfailed` trong 189,60s (19/12/2025) – xem mục 4.

## 1. Quy ước

| Ký hiệu | Ý nghĩa |
|---|---|
| ID | Mã test case, dùng luôn làm tên hàm (`test_sea_01_...`) để truy vết code ↔ tài liệu |
| Priority | P1 = chức năng cốt lõi (chặn nghiệp vụ), P2 = quan trọng, P3 = giao diện/phụ |
| Assertion | Câu lệnh `assert` thật trong code, không phải mô tả mong ước |
| Trạng thái | PASS / FAIL / XFAIL (lỗi website đã biết) / BLOCKED (không đủ điều kiện chạy an toàn) / Out of Scope |

**Nguyên tắc an toàn đã áp dụng:** không tạo đơn hàng thật, không bấm thanh toán, không gửi form đăng ký/liên hệ, không tạo tài khoản, không kiểm thử tải, không vượt CAPTCHA. Mỗi test chạy trong browser context riêng (không dùng lại cookie/giỏ hàng của nhau) và mỗi test tự dọn dữ liệu mình tạo.

## 2. Bảng Test Case

| ID | Chức năng | Mục tiêu | Tiền điều kiện | Dữ liệu | Các bước | Kết quả mong đợi | Assertion | P | File | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|---|
| SMK-01 | Trang chủ | Trang chủ sống và đúng thương hiệu | Site trả HTTP 200 | – | Mở `/` | Tiêu đề chứa "Mulgati" | `TITLE_KEYWORD in home.title()` | P1 | test_smoke.py | PASS |
| SMK-02 | Trang chủ | Header có logo + menu | – | – | Mở `/` | Logo hiển thị, ≥5 link menu | `home.logo_is_visible()`; `len(menu_hrefs()) >= 5` | P1 | test_smoke.py | PASS |
| SMK-03 | Danh mục | Danh mục render sản phẩm | – | – | Mở `/collections/giay-da-nam` | ≥1 thẻ sản phẩm | `card_count() >= 1` | P1 | test_smoke.py | PASS |
| SMK-04 | Chi tiết SP | Trang chi tiết có tên + giá hợp lệ | – | – | Mở link sản phẩm mẫu | Tên khác rỗng, giá > 0 | `product.name()`; `price() > 0` | P1 | test_smoke.py | PASS |
| SMK-05 | Giỏ hàng | Giỏ khởi tạo rỗng, có nút thanh toán | – | – | Mở `/cart` | Tiêu đề đúng, giỏ rỗng, tổng 0, có nút THANH TOÁN | `is_empty()`; `total_amount() == 0`; `checkout_button_visible()` | P1 | test_smoke.py | PASS |
| HOME-01 | Điều hướng | Không có link chết ở menu chính | – | 10 link menu | Gửi HTTP GET từng link | Tất cả trả 200 | `not broken` | P2 | test_home.py | PASS |
| HOME-02 | Điều hướng | Link chân trang không 404 | – | 5 link footer | GET từng link | Tất cả trả 200 | `not broken` | P2 | test_home.py | PASS |
| HOME-03 | Điều hướng (âm bản) | URL không tồn tại phải 404 | – | `/pages/dang-nhap` (trang 404 của site) | GET | HTTP 404 | `http_status(...) == 404` | P2 | test_home.py | PASS |
| HOME-04 | Giao diện | Trang chủ desktop không tràn ngang | – | Viewport 1440 | Mở `/`, so `scrollWidth` với `clientWidth` | Không tràn ngang | `not home.no_horizontal_overflow()` | P3 | test_home.py | PASS |
| HOME-05 | Điều hướng | Logo đưa về trang chủ | Đang ở trang danh mục | – | Bấm logo header | URL về `BASE_URL` | `url.rstrip("/") == BASE_URL` | P2 | test_home.py | PASS |
| SEA-01 | Tìm kiếm (dương bản) | Từ khoá có thật phải ra sản phẩm | – | `giày` | Mở `/search?q=giày` | ≥1 kết quả, không có thông báo "không tìm thấy" | `result_count() > 0`; `not has_no_result_message()` | P1 | test_search.py | PASS |
| SEA-02 | Tìm kiếm | Tiêu đề kết quả chứa từ khoá | – | `giày` | Như SEA-01 | Title chứa "giày" | `search.title_contains("giày")` | P2 | test_search.py | PASS |
| SEA-03 | Tìm kiếm (âm bản) | Từ khoá vô nghĩa phải báo không có | – | `abcxyz-qwerty-9999` | Tìm | 0 kết quả + thông báo "Không tìm thấy" | `has_no_result_message()`; `result_count() == 0` | P1 | test_search.py | PASS |
| SEA-04 | Tìm kiếm (data-driven) | Nhiều từ khoá đều mở được trang kết quả | – | 3 bộ: `giày`, `giày da nam`, `sandal` | Lặp qua từng từ khoá | Title chứa đúng từ khoá | `title_contains(keyword)` | P2 | test_search.py | PASS (3/3) |
| SEA-05 | Tìm kiếm (dữ liệu đặc biệt) | Input lạ không làm vỡ trang / không XSS | – | `<script>alert('xss')</script>`; `'; DROP TABLE products; --`; `giày    da    nam` | Tìm từng payload | Ở lại domain Mulgati, trang có title, không có dialog lạ | `url.startswith(BASE_URL)`; `search.title()`; `not dialogs` | P2 | test_search.py | PASS (3/3) |
| SEA-06 | Tìm kiếm (giá trị biên) | `q` rỗng không gây lỗi máy chủ | – | `q=` | GET `/search?q=` | HTTP 200 | `status == 200` | P2 | test_search.py | PASS |
| COL-01 | Danh mục | Thẻ sản phẩm đủ số lượng, có link và giá > 0 | – | – | Mở danh mục | ≥10 thẻ, ≥10 link `/products`, mọi giá > 0 | `card_count() >= 10`; `all(price > 0)` | P1 | test_collection.py | PASS |
| COL-02 | Sắp xếp | "Giá thấp → cao" cho dãy tăng dần | – | `price-ascending` | Chọn kiểu sắp xếp, chờ dữ liệu đổi | 10 giá đầu tăng dần | `prices == sorted(prices)` | P1 | test_collection.py | PASS |
| COL-03 | Sắp xếp | "Giá cao → thấp" cho dãy giảm dần | – | `price-descending` | Như COL-02 | 10 giá đầu giảm dần | `prices == sorted(prices, reverse=True)` | P1 | test_collection.py | PASS |
| COL-04 | Sắp xếp | Đủ 6 tiêu chí sắp xếp như giao diện công bố | – | – | Đọc `select#collection-sort-by` | Đúng 6 option đã biết | `options == expected` | P3 | test_collection.py | PASS |
| COL-05 | Lọc | Thanh lọc có ≥5 nhóm và có lựa chọn | – | – | Mở danh mục | ≥5 `details.mulgati-filter`, ≥5 lựa chọn lọc | `len(titles) >= 5`; `filter_option_count() >= 5` | P2 | test_collection.py | PASS |
| COL-06 | Lọc | Nhóm "Kích cỡ" hiển thị đủ size | – | – | Đọc `label[data-filter]` trong nhóm size | Mọi giá trị là số, có size 38 | `all(o.isdigit())`; `"38" in options` | P2 | test_collection.py | PASS |
| COL-07 | Tải thêm | Nút "tải thêm" nối thêm sản phẩm | Còn sản phẩm chưa hiển thị | – | Bấm `button.load-more` | Số thẻ sau > trước | `after > before` | P2 | test_collection.py | PASS |
| PDP-01 | Chi tiết SP | Đúng tên và đúng giá | – | SP `MUML1136-01` | Mở PDP | Tên = "Giày Mules Mulgati MUML1136-01", giá = 4.490.000₫ | `name() == PDP_NAME`; `price() == 4_490_000` | P1 | test_product_detail.py | PASS |
| PDP-02 | Chọn size (âm bản) | Chưa chọn size thì nút mua bị khoá | – | – | Mở PDP, không chọn size | Nút disabled, nhãn "CHỌN SIZE" | `add_button_disabled()`; `"CHỌN SIZE" in text` | P1 | test_product_detail.py | PASS |
| PDP-03 | Chọn size | Chọn size xong thì nút mở khoá | – | size 38 | Bấm `label[for='swatch-0-38']` | Nút enabled, nhãn chứa "GIỎ HÀNG" | `not add_button_disabled()`; `"GIỎ HÀNG" in text` | P1 | test_product_detail.py | PASS |
| PDP-04 | Chọn size (biên) | Đủ 8 size 37–44 | – | – | Đọc danh sách nhãn size | Đúng [37..44] | `size_labels() == PDP_SIZES` | P1 | test_product_detail.py | PASS |
| PDP-05 | Chi tiết SP | Có ảnh và khối sản phẩm liên quan | – | – | Mở PDP | ≥1 ảnh hiển thị, ≥1 SP liên quan | `visible_image_count() >= 1`; `related_count() >= 1` | P3 | test_product_detail.py | PASS |
| PDP-06 | Chi tiết SP | Form mua có đúng 8 biến thể size | – | – | Đọc `select#product-select` | 8 option, chứa đủ 37–44 | `len(options) == 8`; `all(size in ...)` | P2 | test_product_detail.py | PASS |
| CAR-01 | Giỏ hàng | Giỏ rỗng hiện thông báo, tổng 0 | – | – | Mở `/cart` | Rỗng, tổng 0 | `is_empty()`; `total_amount() == 0` | P1 | test_cart.py | PASS |
| CAR-02 | Thêm vào giỏ | Thêm đúng sản phẩm, đúng giá | – | size 38 | Dùng form `[action='/cart/add']` (xem BUG-02) | Ở `/cart`, có tên SP, tổng = 4.490.000₫ | `not is_empty()`; `PDP_NAME in line_text()`; `total_amount() == expected` | P1 | test_cart.py | PASS |
| CAR-03 | Đổi số lượng | Bấm "+" thì số lượng 2, tổng gấp đôi | Đã có 1 SP | – | Bấm `.btn-right-quantity` | qty = 2, tổng = 8.980.000₫ | `quantity() == "2"`; `total_amount() == unit*2` | P1 | test_cart.py | PASS |
| CAR-04 | Xoá khỏi giỏ | Xoá hết thì giỏ rỗng | Đã có 1 SP | – | Bấm `a[href*='quantity=0']` | Rỗng, tổng 0 | `is_empty()`; `total_amount() == 0` | P1 | test_cart.py | PASS |
| CAR-05 | Thanh toán | Nút THANH TOÁN có hiển thị | – | – | Mở giỏ, KHÔNG bấm nút | Nút hiển thị | `checkout_button_visible()` | P2 | test_cart.py | PASS |
| ACC-01 | Đăng nhập | Form đủ ô nhập, mật khẩu bị che | – | – | Mở `/account/login` | Có email, password (type=password), nút Đăng nhập | `email_field_visible()`; `password_is_masked()`; `sign_in_button_visible()` | P2 | test_account.py | PASS |
| ACC-02 | Đăng nhập (dữ liệu đầu vào) | Ô nhập giữ đúng giá trị đã gõ | – | email/password giả | Gõ rồi đọc lại `input_value()` | Giá trị khớp chính xác | `input_value() == FAKE_LOGIN[...]` | P2 | test_account.py | PASS |
| ACC-03 | Đăng ký | Đủ 5 trường bắt buộc + có reCAPTCHA | – | – | Mở `/account/register`, không submit | 5 trường + reCAPTCHA tồn tại | `register_form_ready()`; `has_captcha()` | P2 | test_account.py | PASS |
| ACC-04 | Phân quyền (âm bản) | Vào `/account` khi chưa đăng nhập bị chặn | Chưa đăng nhập | – | Mở `/account` | Bị đưa về trang đăng nhập | `LOGIN_PATH in page.url` | P1 | test_account.py | PASS |
| RES-01 | Responsive | Trang chủ mobile không tràn ngang | – | 390×844 | Mở `/` trên context mobile | Không tràn ngang | `not no_horizontal_overflow()` | P2 | test_responsive.py | PASS |
| RES-02 | Responsive | Hamburger mở menu mobile có mục chính | – | 390×844 | Bấm `#mobile-menu-button` | Menu mở, ≥5 mục, có mục "GIÀY" | `mobile_menu_is_open()`; `len(items) >= 5`; `any("GIÀY" in ...)` | P2 | test_responsive.py | PASS |
| RES-03 | Responsive | Danh mục mobile không tràn ngang, có sản phẩm | – | 390×844 | Mở danh mục | `scrollWidth <= innerWidth + 1`, ≥1 thẻ | `card_count() >= 1` + so scrollWidth | P2 | test_responsive.py | PASS |
| RES-04 | Responsive | PDP trên tablet vẫn dùng được | – | 820×1180 | Mở PDP | Tên đúng, nút thêm giỏ hiển thị | `name() == PDP_NAME`; `add_button().is_visible()` | P2 | test_responsive.py | PASS |
| BUG-01 | Tìm kiếm | Bấm icon tìm kiếm phải mở khung tìm kiếm | – | – | Bấm `.js-open-search-drawer`, đọc `#search-drawer` | Khung mở, không `inert`, nằm trong viewport | `not state["inert"]`; `state["in_viewport"]` | P1 | test_known_bugs.py | **XFAIL** |
| BUG-02 | Thêm vào giỏ | Nút "THÊM VÀO GIỎ HÀNG" phải thêm được hàng | Đã chọn size | size 38 | Bấm `#add-to-cart` | Hiện thông báo thêm thành công | `success_modal_visible()` | P1 | test_known_bugs.py | **XFAIL** |
| BUG-03 | Điều hướng | Nút "back to top" phải cuộn về đầu | Đã cuộn xuống đáy | – | Bấm `.back-to-top` | `scrollY < 100` | `after < 100` | P3 | test_known_bugs.py | **XFAIL** |

## 3. Những phần KHÔNG kiểm thử tự động được (BLOCKED / Out of Scope)

Đây là các hạng mục **không được đánh dấu PASS**. Lý do cụ thể, không suy đoán:

| Hạng mục | Trạng thái | Lý do (bằng chứng) |
|---|---|---|
| Áp dụng bộ lọc sản phẩm (chọn size/màu rồi xem kết quả) | **BLOCKED** | Bấm `label[data-filter='38']` sau khi mở `<details>` và cả set checkbox + `dispatchEvent('change')` đều không lọc: số thẻ giữ nguyên 12, không sinh request, không có "chip" lọc. Test COL-05/06 chỉ xác nhận **giao diện** lọc có đủ nhóm/option. Cần kiểm tra thủ công để biết đây là lỗi website hay do theme chặn automation. |
| Đăng nhập / đăng ký thật | **BLOCKED** | Form có reCAPTCHA v3 (`[name=g-recaptcha-response]`), submit sẽ tạo phiên/tài khoản thật → vi phạm điều kiện "không tạo dữ liệu thật". ACC-01..03 chỉ kiểm tra giao diện và khả năng nhận dữ liệu. |
| Thanh toán / đặt hàng | **Out of Scope** | Tạo đơn thật ảnh hưởng hoạt động kinh doanh. CAR-05 chỉ khẳng định nút tồn tại, **không bấm**. |
| Mã giảm giá, phí vận chuyển, tính tiền khi thanh toán | **Out of Scope** | Cần đơn hàng thật + bước thanh toán. |
| Form liên hệ / đăng ký nhận tin | **Out of Scope** | Gửi form thật sẽ tạo dữ liệu phía website. |
| Kiểm thử tải / hiệu năng / stress | **Out of Scope** | Điều kiện dự án cấm gây ảnh hưởng website thật. |
| Kiểm thử đa trình duyệt thật (Firefox/Safari) | **Chưa chạy** | Mới chạy Chromium. Cấu hình đã sẵn sàng (`pytest --browser firefox`) nhưng chưa cài Playwright Firefox trên máy này và chưa đưa vào CI để tránh tăng thời gian. |
| CAPTCHA, cơ chế chống bot của Cloudflare | **Out of Scope** | Cấm vượt cơ chế bảo vệ. Nếu Cloudflare chặn, fixture `site_alive` tự `pytest.skip` để không báo PASS giả. |

## 4. Kết quả thực thi

Lệnh chạy (Windows, PowerShell):

```powershell
cd tuan-10
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m playwright install chromium
python -m pytest            # toàn bộ
python -m pytest -m smoke   # chỉ smoke (dùng cho CI)
```

Kết quả thật, lưu ở `reports/report.html` + `reports/pytest.log`:

| Lần chạy | Lệnh | Kết quả | Thời gian |
|---|---|---|---|
| 1 | `pytest -m smoke` | 5 passed | 27,28s |
| 2 | `pytest` (toàn bộ, trước khi sửa 6 lỗi locator) | 6 failed, 40 passed, 2 xfailed | 208,00s |
| 3 | `pytest tests/test_collection.py tests/test_cart.py` | 12 passed | 68,24s |
| 4 | `pytest` (sau khi sửa) | 1 failed, 45 passed, 2 xfailed | 187,47s |
| 5 | `pytest` **chốt** | **46 passed, 3 xfailed** | **189,60s** |
| 6 | `pytest` chạy lặp lại để kiểm tra độ ổn định | **46 passed, 3 xfailed** | **190,83s** |

Phân loại các lỗi đã gặp khi xây dựng test (giống yêu cầu phân biệt lỗi trong đề):

| Lỗi | Loại | Cách xử lý |
|---|---|---|
| Giỏ hàng đọc bằng `#cart-view tr` ra 0 dòng | Lỗi code test (locator sai) | Đổi sang `div.cart-col-product` |
| Bấm `#add-to-cart` bị trùng 2 nút (desktop + mobile) | Lỗi code test | Thêm helper `first_visible()` |
| Sắp xếp không đổi dữ liệu ngay | Lỗi timing | `wait_until_sorted()` chờ theo DOM, thử lại 2 lần, không `sleep` |
| Nút thêm giỏ không phản hồi | **Lỗi website (BUG-02)** | Không sửa assertion; dùng workaround form `action=/cart/add` cho test giỏ hàng và tách riêng test BUG-02 dạng `xfail` |
| Khung tìm kiếm không mở | **Lỗi website (BUG-01)** | Test riêng `xfail` |
| Back-to-top không cuộn | **Lỗi website (BUG-03)** | Test riêng `xfail` |
| Cloudflare challenge | Lỗi môi trường/chặn bot | Fixture `site_alive` → `pytest.skip` (không PASS giả) |

## 5. Ghi chú về 3 lỗi website (xfail có kiểm soát)

`xfail(strict=True)` nghĩa là: **nếu website được sửa và test PASS, bộ test sẽ báo FAIL (XPASS)** để buộc nhóm cập nhật tài liệu – không có chuyện "lỗi âm thầm thành PASS".

1. **BUG-01** – Icon tìm kiếm (`.js-open-search-drawer`) tồn tại nhưng bấm không mở `#search-drawer` (vẫn `inert`, còn ở `x=1463` ngoài viewport 1440). Người dùng vẫn tìm được bằng URL `/search?q=...` nên đây là lỗi UI, không chặn nghiệp vụ.
2. **BUG-02** – Nút `#add-to-cart`: sau khi chọn size, nhãn đổi thành "THÊM VÀO GIỎ HÀNG" và nút bật, nhưng bấm không sinh request, giỏ vẫn 0 sản phẩm, modal thành công không hiện. Đây là **lỗi nghiêm trọng nhất** (chặn luồng mua hàng). Bằng chứng phụ: submit thẳng `form[action='/cart/add']` thì giỏ có hàng và tổng tiền đúng ⇒ lỗi ở lớp JavaScript của nút, không phải ở server.
3. **BUG-03** – Nút `.back-to-top` bị CSS đặt `right: -80px` (ngoài màn hình) và handler click không cuộn trang (`scrollY` giữ nguyên 7579 sau 4s).
