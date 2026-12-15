# Ghi chú tuần 08 — Chức năng 3: Trang web trong ứng dụng (WebView)

- **Team:** A4 (App — Swag Labs Android, Appium 2 + UiAutomator2, Python)
- **Chức năng 3:** mở menu → chọn WEBVIEW → nhập địa chỉ → kiểm tra trang web được mở.
- **File bài kiểm thử:** `tuan-08/test_webview.py` (3 bài)
- **Báo cáo:** `tuan-08/report.html` (báo cáo toàn bộ 28 bài của team, 1 file duy nhất)
- **Ảnh bằng chứng:** `tuan-08/anh/`

## 1. Ba bài kiểm thử của chức năng 3

| Mã | Tên bài | Loại | Kết quả mong đợi |
|----|---------|------|------------------|
| TC-08-01 | `test_open_webview_success` | Thành công | Nhập `https://www.example.com` → trang web mở, tiêu đề trang là “Example Domain” |
| TC-08-02 | `test_open_webview_invalid_url_shows_error` | **Trường hợp sai** | Nhập `abc` → hiện lỗi “Please provide a correct https url”, vẫn ở màn hình nhập URL |
| TC-08-03 | `test_cancel_webview_returns_to_products` | **Huỷ bỏ** | Mở màn hình WEBVIEW rồi bấm Back → quay về màn hình PRODUCTS |

Không dùng `time.sleep` ở bất kỳ chỗ nào; mọi chỗ chờ đều dùng `WebDriverWait` + `expected_conditions`.

## 2. Chạy cả bộ kiểm thử bằng một lệnh

```bash
adb devices                     # thiết bị: ATLSVB4103012319
appium --port 4723              # bật Appium server (terminal riêng)
pip install pytest-html         # cài plugin báo cáo
pytest --html=tuan-08/report.html --self-contained-html
```

Kết quả lần chạy dùng để nộp: **28 passed, 0 failed** — thời gian 6 phút 51 giây (411,43 s).

Ngoài báo cáo thật, nhóm còn cố ý tạo một bài sai để xem báo cáo hiển thị lỗi ra sao:
`tuan-08/report_loi_mau.html` (chạy một bài `assert 1 + 1 == 3`).

## 3. Trả lời câu hỏi phần đọc

**Vì sao nên tạo báo cáo dạng một file duy nhất khi gửi cho người khác?**
Vì báo cáo pytest-html mặc định kéo theo thư mục `assets/` (CSS, JS, ảnh). Nếu gửi thiếu thư mục đó thì người nhận mở file sẽ thấy trang trắng hoặc mất định dạng. Dùng `--self-contained-html` thì toàn bộ CSS/JS được nhúng thẳng vào file `.html`, chỉ cần gửi đúng một file là mở được bằng trình duyệt, không phụ thuộc đường dẫn máy của người gửi.

**Chuyển sang ngữ cảnh trang web (WebView) bằng lệnh nào?**
Trong Appium dùng `driver.contexts` để xem danh sách ngữ cảnh (thường có `NATIVE_APP` và `WEBVIEW_<tên app>`), sau đó `driver.switch_to.context("WEBVIEW_com.swaglabsmobileapp")` để chuyển sang, làm việc xong thì `driver.switch_to.context("NATIVE_APP")` để quay lại. Trên máy của nhóm, lệnh chuyển ngữ cảnh bị lỗi `No Chromedriver found that can automate Chrome '158.0.8127'` vì Appium cần chromedriver đúng phiên bản của WebView trên máy; nhóm xử lý bằng cách xác minh trang đã mở qua cổng DevTools của WebView (xem mục 6).

## 4. Phần viết của từng thành viên

**Dương Tấn Dũng**
Tuần này em viết 3 bài kiểm thử cho WebView. Khó nhất là tìm đúng cách xác định phần tử, vì màn hình nhập URL không có `resource-id` như app My Demo App mà chỉ có accessibility id dạng chữ: ô nhập là `test-enter a https url here...`, nút là `test-GO TO SITE`. Em đọc mã nguồn của app (file bundle trong APK) để biết chính xác các nhãn đó thay vì đoán. Em cũng hiểu thêm rằng một bài kiểm thử tốt phải chờ đúng điều kiện (phần tử hiện ra, trang nạp xong) chứ không chờ theo số giây.

**Vũ Văn Toàn**
Em phụ trách kiểm tra lại các locator trên máy thật bằng Appium Inspector và chụp ảnh bằng chứng cho cả 3 bài. Em học được là bấm xong nút “GO TO SITE” thì phải chờ phần tử `android.webkit.WebView` xuất hiện, vì lúc trang đang tải thì cây giao diện chưa có phần tử này. Ngoài ra em thấy màn hình WEBVIEW dùng chung header với app nên ảnh chụp phải chụp cả phần header để người xem biết đang ở đúng màn hình.

**Nguyễn Đình Chiến**
Em cài `pytest-html`, chạy cả bộ kiểm thử bằng một lệnh và mở báo cáo bằng trình duyệt. Em thử cố ý làm một bài sai để xem báo cáo hiển thị lỗi: phần “FAILED” có màu đỏ, bấm vào tên bài sẽ thấy dòng `assert` bị sai và thông báo lỗi. Em cũng phát hiện chạy `pytest` từ thư mục gốc bị lỗi `import file mismatch` do hai file trùng tên nằm ở hai thư mục khác nhau; cả nhóm đã gộp lại (xem mục 5).

**Dương Đức Minh**
Em đọc tài liệu Appium – Managing contexts và tìm cách chứng minh “trang đã mở” khi không chuyển được sang ngữ cảnh WEBVIEW. Cách nhóm dùng: bật cầu nối ADB tới DevTools của WebView (`adb forward tcp:9222 localabstract:webview_devtools_remote_<pid>`), đọc `/json/list` và lấy tiêu đề trang. Nhờ vậy bài kiểm thử kiểm tra được đúng nội dung trang (tiêu đề “Example Domain” và địa chỉ `https://www.example.com/`) chứ không chỉ kiểm tra “đã bấm được nút”.

## 5. Ghi chú dùng AI

Nhóm có dùng AI hỗ trợ trong tuần này. Đã hỏi AI:
- cách đọc đúng accessibility id của màn hình WebView trong APK → AI trả lời đúng, khớp với kết quả soi bằng Appium Inspector.
- vì sao chuyển ngữ cảnh WEBVIEW báo thiếu chromedriver → AI giải thích đúng nguyên nhân (Appium cần chromedriver khớp phiên bản WebView) và gợi ý cách xác minh thay thế bằng DevTools; nhóm đã tự chạy thử và kiểm chứng lại.
- cách sửa lỗi `import file mismatch` khi chạy cả bộ test → đúng, nhóm làm theo và bộ test chạy được bằng một lệnh.

Phần chạy thử, kiểm chứng locator, chụp ảnh bằng chứng và viết lại ghi chú này do các thành viên thực hiện trên máy thật.

## 6. Phát hiện về ứng dụng (ghi lại để tuần 9 xử lý)

Đề bài gợi ý nhập `https://the-internet.herokuapp.com`. Với Swag Labs 2.7.1, địa chỉ này **không mở được**: mã nguồn app kiểm tra URL bằng biểu thức chính quy `^((https):\/\/www.)+...` nên địa chỉ bắt buộc phải có `www.`, còn `https://the-internet.herokuapp.com` thì không có. Vì vậy bài TC-08-01 dùng `https://www.example.com` (trang tĩnh, nhẹ, tiêu đề ổn định) và bài TC-08-02 dùng đúng hành vi báo lỗi này như một trường hợp sai.

## 7. Danh sách bài kiểm thử còn lỗi hoặc chưa ổn định

- Lần chạy dùng để nộp (`report.html`): **28/28 bài thành công**, không có bài lỗi.
- Bài có nguy cơ “lúc được lúc không” (đã ghi lại để tuần 9 theo dõi):
  - `tuan-08/test_webview.py::test_open_webview_success` — phụ thuộc mạng của điện thoại để nạp `https://www.example.com`; nếu mạng chậm, chờ tối đa 20 giây vẫn có thể chưa nạp xong.
  - `tuan-06/test_a2_cart.py::test_drag_and_drop_*` — thao tác kéo/thả nhạy cảm với toạ độ màn hình.
  - `tuan-06/test_a3_scroll*.py` — cuộn danh sách có thể khác nhau nếu app mở lại ở vị trí cuộn cũ.
- Lỗi đã gặp và đã sửa ngay trong tuần 8: hai file kiểm thử trùng tên (`test_a4_appium_session_menu.py`, `test_a3_scroll_screenshot.py`) nằm ở thư mục gốc và trong thư mục tuần làm `pytest` báo `import file mismatch`; đã chuyển hai file vào thư mục tuần tương ứng và đổi tên cho không trùng.
