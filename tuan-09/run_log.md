# Tuần 9 — Nhật ký chạy kiểm thử (độ ổn định)

Mục tiêu tuần 9: chạy lại **toàn bộ bộ kiểm thử** nhiều lần liên tiếp trên điện thoại thật
để chứng minh bộ test không flaky, rồi ghi lại số liệu thật.

## Môi trường

| Thành phần | Giá trị |
|---|---|
| Điện thoại | Honor, Android 16, model ATLSVB4103012319 |
| Kết nối | ADB qua cáp USB (serial `ATLSVB4103012319`) |
| Appium | 3.8.0 (`appium` toàn cục, `appium:uiautomator2`) |
| Python | 3.14.8 |
| pytest | 8.x + `pytest-html` 4.2.0 |
| Ứng dụng | Sauce Labs My Demo App 2.7.1 (`com.swaglabsmobileapp`) |
| Ngày chạy | 15/12/2026 – 16/12/2026 |

## Lệnh chạy

```bash
# Bật Appium server trước (terminal riêng)
appium --address 127.0.0.1 --port 4723

# Chạy toàn bộ bộ kiểm thử + xuất báo cáo HTML tự chứa
pytest -q --html=tuan-08/report.html --self-contained-html
```

## Kết quả 3 lần chạy liên tiếp

| Lần | Số test | Kết quả | Thời gian |
|---|---|---|---|
| 1 | 28 | **28 passed** | 426,36 giây (7 phút 06) |
| 2 | 28 | **28 passed** | 428,56 giây (7 phút 08) |
| 3 | 28 | **28 passed** | 424,01 giây (7 phút 04) |

→ 3/3 lần xanh, không có test nào flaky. Log thô: `run_3lan_v3.log`.

Phân bố test theo tuần:

| Thư mục | Số test |
|---|---|
| `tuan-04/` | 1 |
| `tuan-05/` | 3 |
| `tuan-06/` | 16 |
| `tuan-07/` | 5 |
| `tuan-08/` | 3 |
| **Tổng** | **28** |

## Lỗi flaky đã gặp và cách sửa (quan trọng)

Trước khi sửa, chạy liên tiếp 3 lần chỉ được `13 failed / 15 passed`, `10 failed / 18 passed`,
`28 passed` — rất không ổn định.

**Nguyên nhân gốc:** màn hình điện thoại tự tắt (dozing) và/hoặc còn màn hình khoá.
Khi màn hình tắt, UiAutomator2 không đọc được cây giao diện nên mọi `find_element`
đều ném `NoSuchElementException`, `TimeoutException` hoặc
`StaleElementReferenceException` — lỗi trông như sai locator nhưng thực chất là môi trường.

Bằng chứng: `adb shell input keyevent 223` (tắt màn hình) rồi chạy
`pytest tuan-05/test_login.py::test_login_success` → fail sau 24 giây.

**Cách sửa:** thêm `conftest.py` ở gốc repo:

- fixture `keep_device_awake` (scope session): đặt `screen_off_timeout` = 30 phút,
  bật `svc power stayon usb`, khôi phục cài đặt cũ khi chạy xong;
- fixture `awake_before_each_test`: trước **mỗi** test gửi `input keyevent 224`
  (WAKEUP) + `wm dismiss-keyguard`, vì mỗi test mở một Appium session mới.

Sau khi thêm, 3 lần chạy liên tiếp đều 28/28.

Các lỗi khác đã sửa trong 2 tuần này:

| Lỗi | Nguyên nhân | Cách sửa |
|---|---|---|
| `import file mismatch` khi chạy `pytest` từ gốc repo | 2 file test nằm ở gốc trùng tên module trong `tuan-06/`, `tuan-07/` | `git mv` vào đúng thư mục tuần (`tuan-06/test_a3_scroll_screenshots.py`, `tuan-07/test_a4_menu_swaglabs.py`) và xoá `__pycache__` |
| Không đọc được nội dung WebView | `driver.switch_to.context("WEBVIEW_...")` cần chromedriver khớp Chrome 158, tải về vẫn fail | Bỏ hẳn context switch, đọc tiêu đề trang qua DevTools: `adb forward tcp:9222 localabstract:webview_devtools_remote_<pid>` rồi `GET /json/list` |
| Test fail vì `time.sleep` cố định | Chờ cứng không theo trạng thái màn hình | Thay bằng `WebDriverWait` / `expected_conditions` |

## Ghi chú

- Lỗi mẫu trong `tuan-08/report_loi_mau.html` là báo cáo **cố ý sai** (assert 1+1==3) để minh hoạ cách đọc báo cáo khi test fail.
- Báo cáo HTML của lần chạy cuối: `tuan-08/report.html` (28 test, toàn bộ passed).
- Chạy lại đúng 3 lần nữa nếu máy đổi thiết bị/ROM: cùng lệnh ở trên.
