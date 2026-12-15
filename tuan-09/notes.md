# Tuần 9 — Báo cáo tổng kết bài tập kiểm thử tự động (App Android + Appium + ADB)

## 1. Mục tiêu và kết quả

Bài tập 9 tuần yêu cầu xây dựng bộ kiểm thử tự động cho ứng dụng Android thật, chạy qua Appium
kết nối ADB tới điện thoại thật (không dùng emulator). Nhóm chọn **Sauce Labs My Demo App 2.7.1**
(`com.swaglabsmobileapp`) vì app có đủ luồng đăng nhập, sắp xếp, giỏ hàng, đăng xuất và WebView.

Kết quả cuối cùng: **28 test tự động, chạy 3 lần liên tiếp đều 28/28 passed** trên điện thoại
Honor (Android 16), tổng thời gian ~7 phút một lần chạy.

| Tuần | Nội dung | Số test | Trạng thái |
|---|---|---|---|
| 4 | Làm quen Appium, smoke test mở app | 1 | ✅ |
| 5 | Form đăng nhập: thành công / bị khoá / để trống mật khẩu | 3 | ✅ |
| 6 | Sắp xếp, giỏ hàng, drag & drop, scroll, gesture, chụp ảnh | 16 | ✅ |
| 7 | Đăng xuất, đăng nhập lại, huỷ hộp thoại, chặn truy cập khi chưa login | 5 | ✅ |
| 8 | WebView: mở URL hợp lệ, URL sai báo lỗi, huỷ quay về | 3 | ✅ |
| 9 | Chạy lặp 3 lần chứng minh độ ổn định + báo cáo | — | ✅ |

## 2. Kiến trúc bộ kiểm thử

```
kiemthu_02/
├── conftest.py            # fixture chung: giữ điện thoại thức, mở khoá màn hình
├── tuan-04/test_smoke.py
├── tuan-05/test_login.py
├── tuan-06/               # test_a1_sort, a2_cart, a3_scroll, a3_scroll_screenshots
├── tuan-07/               # test_dang_xuat, test_a4_menu_swaglabs, test_a4_appium_session_menu
├── tuan-08/test_webview.py
└── tuan-09/               # run_log.md, notes.md, video.md
```

- Mỗi file test tự tạo `webdriver.Remote` với `UiAutomator2Options`
  (`platformName=Android`, `appium:automationName=UiAutomator2`, `appium:noReset=True`).
- Không dùng `time.sleep` cố định: chờ theo trạng thái bằng `WebDriverWait` +
  `expected_conditions`, bắt `TimeoutException` để hiển thị thông báo lỗi có nghĩa.
- Locator dùng accessibility id `test-...` do app sinh ra (ví dụ `test-Username`,
  `test-LOGIN`, `test-Menu`, `test-WEBVIEW`, `test-GO TO SITE`) → bền hơn XPath theo text.
- Ảnh chụp màn hình minh chứng nằm trong `tuan-0X/anh/`.

## 3. Ba vấn đề kỹ thuật khó nhất và cách giải quyết

1. **Màn hình điện thoại tự tắt làm cả bộ test fail** — lỗi trông như sai locator
   (`NoSuchElementException`) nhưng nguyên nhân là màn hình dozing/khoá. Đã sửa ở
   `conftest.py`: đánh thức màn hình trước mỗi test + đặt `screen_off_timeout` 30 phút.
   Chi tiết và số liệu trong `tuan-09/run_log.md`.
2. **Không đọc được nội dung WebView** — cách chuẩn `switch_to.context("WEBVIEW_...")`
   đòi chromedriver khớp phiên bản Chrome của máy (158.0.8127), tải tự động vẫn fail.
   Giải pháp: dùng DevTools remote debugging của WebView
   (`adb forward tcp:9222 localabstract:webview_devtools_remote_<pid>` rồi gọi `/json/list`)
   để lấy tiêu đề + URL trang. Cách này không cần chromedriver và đã kiểm chứng trên máy thật.
3. **Lỗi `import file mismatch`** khi chạy `pytest` từ gốc repo do 2 file test nằm sai vị trí
   (trùng tên module với file trong `tuan-06/`, `tuan-07/`). Đã `git mv` về đúng thư mục tuần.

## 4. Phân công và phần viết của từng thành viên

**Dương Tấn Dũng** — Phụ trách tuần 4–5 (smoke test, đăng nhập). Phần viết:
dựng khung project, cấu hình `UiAutomator2Options` kết nối ADB tới máy thật và viết 3 test
đăng nhập (thành công, user bị khoá, để trống mật khẩu). Học được: `WebDriverWait` tốt hơn
`time.sleep`; locator nên dùng accessibility id thay vì XPath theo toạ độ.

**Vũ Văn Toàn** — Phụ trách tuần 6 (sắp xếp, giỏ hàng). Phần viết:
16 test cho sắp xếp theo tên/giá, thêm–xoá sản phẩm, drag & drop, scroll, gesture và chụp ảnh.
Học được: phân biệt `ActionChains`, `ScrollGesture` và `UiScrollable`; mỗi loại phù hợp một
tình huống khác nhau.

**Nguyễn Đình Chiến** — Phụ trách tuần 7 (đăng xuất) và tuần 9 (độ ổn định).
Phần viết: 5 test đăng xuất/đăng nhập lại/huỷ hộp thoại/chặn truy cập khi chưa login;
điều tra lỗi flaky do màn hình tắt, viết `conftest.py` và chạy lặp 3 lần để chứng minh ổn định,
tổng hợp `run_log.md`.

**Dương Đức Minh** — Phụ trách tuần 8 (WebView). Phần viết: 3 test WebView
(mở URL `https://www.example.com`, URL sai hiện `Please provide a correct https url`,
bấm back quay về danh sách sản phẩm) và phần đọc nội dung WebView qua DevTools.
Học được: DevTools protocol là cách nhẹ nhất để kiểm tra nội dung WebView khi không muốn
phụ thuộc chromedriver; cũng phát hiện bug của app: URL `https://the-internet.herokuapp.com`
không mở được vì regex của app bắt buộc có `www.`.

## 5. Khai báo sử dụng AI

Nhóm có dùng AI (trợ lý lập trình) để: đọc bundle JS của app tìm accessibility id, soạn khung
test, gợi ý cách chờ và cách đọc WebView. Mọi đoạn code đều được chạy thật trên điện thoại
thật trước khi đưa vào bài; số liệu trong `run_log.md` là kết quả chạy thực tế, không phải
số liệu mô phỏng.

## 6. Tự đánh giá

- Điểm mạnh: test chạy trên thiết bị thật, có ảnh minh chứng, có báo cáo HTML, không dùng
  `time.sleep`, đã xử lý lỗi môi trường (màn hình tắt) đúng gốc vấn đề.
- Điểm còn hạn chế: chưa chạy song song nhiều thiết bị (chỉ một máy), chưa có CI tự động,
  video demo do nhóm tự quay (xem `video.md`).
- Hướng phát triển: thêm `pytest-xdist` + nhiều thiết bị, đóng gói vào GitHub Actions với
  `reactivecircus/android-emulator-runner`.
