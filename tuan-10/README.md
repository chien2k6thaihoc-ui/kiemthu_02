# Tuần 10 – Automation Testing website Mulgati

Bộ kiểm thử tự động **chạy được thật** cho website bán giày https://www.mulgati.com/ — website thật, không có mã nguồn, không có tài khoản test.

Kết quả lần chạy chốt: **46 passed, 3 xfailed** (189,60s) trên Windows + Chromium, chạy lặp lại lần 2 cũng **46 passed, 3 xfailed** (190,83s).

Tài liệu đi kèm:

- [testcases.md](testcases.md) – 49 test case đầy đủ + phần BLOCKED/Out of Scope + kết quả chạy thật.
- [nghien-cuu-nhom-01.md](nghien-cuu-nhom-01.md) – phân tích 2 repo của nhóm 1 (25 câu, kèm `path:line`), bảng chọn lọc kỹ thuật và so sánh nhóm 1 ↔ nhóm 2.

## 1. Công nghệ và lý do chọn

| Thành phần | Phiên bản | Vai trò |
|---|---|---|
| Python | 3.14 | Ngôn ngữ viết test (nhóm đã quen từ tuần 04–09) |
| pytest | 9.1.1 | Test runner: fixture, marker, `-k`, `-m`, report |
| Playwright | 1.66.0 | Điều khiển trình duyệt (auto-wait, trace, screenshot) |
| pytest-playwright | 0.10.0 | Fixture `page`/`browser`/`context`, cờ `--browser`, `--screenshot`, `--tracing` |
| pytest-html | 4.2.0 | Xuất `reports/report.html` |
| Chromium | theo Playwright | Trình duyệt chạy test (desktop 1440×900, mobile 390×844, tablet 820×1180) |

Vì sao Playwright thay vì Selenium: Playwright tự chờ phần tử (auto-waiting) nên gần như không cần `sleep`, có sẵn screenshot-on-failure + trace (debug bằng video/step), chạy headless nhanh và ổn định trên GitHub Actions Linux; `pytest-playwright` cho sẵn fixture nên code test ngắn, sinh viên đọc hiểu được. Cypress bị loại vì chỉ chạy Chromium/Electron theo mô hình riêng, không dùng chung pytest với các tuần trước và khó test site thật bị Cloudflare hơn.

## 2. Cài đặt trên Windows

```powershell
cd tuan-10
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m playwright install chromium
```

## 3. Cách chạy

```powershell
python -m pytest                          # toàn bộ (49 test, ~3 phút)
python -m pytest -m smoke                 # chỉ smoke (dùng cho CI)
python -m pytest -m regression            # chỉ regression
python -m pytest tests/test_cart.py       # theo nhóm chức năng
python -m pytest tests/test_cart.py::test_car_02_add_product_appears_in_cart   # 1 test
python -m pytest -k sort                  # theo tên
python -m pytest --headed                 # xem trình duyệt chạy
python -m pytest --browser firefox        # đổi trình duyệt (cần playwright install firefox)
```

Biến môi trường tuỳ chọn:

| Biến | Mặc định | Ý nghĩa |
|---|---|---|
| `MULGATI_BASE_URL` | `https://www.mulgati.com` | Trỏ sang môi trường khác |
| `MULGATI_HEADLESS` | `1` | `0` để xem trình duyệt |

Kết quả: `reports/report.html` (báo cáo), `reports/pytest.log` (log), `reports/artifacts/` (screenshot + trace của test fail).

## 4. Cấu trúc thư mục

```
tuan-10/
├── config.py              # URL, timeout, viewport, danh sách link/thông tin SP mẫu
├── utils.py               # parse giá, gọi HTTP check link, phát hiện Cloudflare
├── conftest.py            # fixture: site_alive, home, collection, product, cart, account, mobile/tablet
├── pytest.ini             # addopts: report, log, screenshot, trace, marker
├── requirements.txt
├── testcases.md           # danh sách test case đầy đủ + mục BLOCKED/BUG
├── nghien-cuu-nhom-01.md  # phân tích bài nhóm 1 + bảng chọn lọc kỹ thuật
├── pages/
│   ├── base_page.py       # hàm dùng chung: open, url, title, has_text, first_visible
│   ├── home_page.py
│   ├── search_page.py
│   ├── collection_page.py
│   ├── product_page.py
│   ├── cart_page.py
│   └── account_page.py
├── data/testdata.py       # từ khoá, payload đặc biệt, tài khoản giả, size mẫu
└── tests/
    ├── test_smoke.py          # 5 smoke
    ├── test_home.py           # 5 (link, 404, tràn ngang, logo)
    ├── test_search.py         # 6 (gồm 2 test data-driven)
    ├── test_collection.py     # 7 (hiển thị, sắp xếp, lọc, tải thêm)
    ├── test_product_detail.py # 6 (tên/giá, chọn size, biến thể, ảnh)
    ├── test_cart.py           # 5 (rỗng, thêm, đổi số lượng, xoá, nút thanh toán)
    ├── test_account.py        # 4 (đăng nhập/đăng ký: chỉ giao diện)
    ├── test_responsive.py     # 4 (mobile/tablet)
    └── test_known_bugs.py     # 3 lỗi website, đánh dấu xfail
```

Mỗi trang web là một **Page Object**: locator nằm trong class, test chỉ gọi hành động nghiệp vụ (`cart.increase_quantity()`, `collection.sort_by(...)`). Nhờ vậy khi Mulgati đổi giao diện chỉ cần sửa 1 file page object, không sửa test.

## 5. Ba lỗi website phát hiện được

Được ghi bằng `xfail(strict=True)` trong `tests/test_known_bugs.py` — không giả PASS, và nếu website sửa xong thì CI sẽ báo XPASS để nhóm cập nhật.

| Mã | Lỗi | Bằng chứng |
|---|---|---|
| BUG-01 | Icon tìm kiếm không mở khung tìm kiếm | `#search-drawer` vẫn `inert`, toạ độ x=1463 ngoài viewport 1440 |
| BUG-02 | Nút "THÊM VÀO GIỎ HÀNG" không thêm được sản phẩm | Bấm không sinh request, giỏ vẫn 0 SP, không hiện modal; submit thẳng `form[action='/cart/add']` thì giỏ có hàng ⇒ lỗi ở JS của nút |
| BUG-03 | Nút "back to top" không cuộn trang | `scrollY` giữ nguyên 7579 sau 4s; nút còn bị đặt `right: -80px` ngoài màn hình |

Chi tiết lỗi + 6 lỗi code test đã sửa trong quá trình làm: xem [testcases.md](testcases.md) mục 4–5.

## 6. An toàn khi test website thật

- Không tạo đơn, không thanh toán, không submit form đăng ký/liên hệ, không tạo tài khoản.
- Mỗi test dùng **browser context riêng** (giỏ hàng/cookie độc lập); test giỏ hàng tự xoá sạch sản phẩm sau khi chạy.
- Fixture `site_alive` kiểm tra HTTP 200 và phát hiện trang Cloudflare → `pytest.skip` thay vì báo lỗi/PASS giả.
- Chạy tuần tự, 1 worker, không retry hàng loạt: `pytest -p no:randomly` mặc định, CI dùng `concurrency` để không có 2 workflow cùng đánh website.

## 7. CI (GitHub Actions)

Workflow `.github/workflows/web-tests.yml`:

- `push` + `pull_request`: chạy bộ **smoke** (5 test, ~30s) → kết quả hiện ở tab Actions/PR check.
- `workflow_dispatch`: chạy **toàn bộ** 49 test (tuỳ chọn).
- Luôn upload `reports/` (HTML + log + screenshot/trace) thành artifact.
