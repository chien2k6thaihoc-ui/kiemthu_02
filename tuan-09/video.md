# Video demo 3 phút — Team A4 (Swag Labs / Appium)

> **Link video:** *(dán link Google Drive / YouTube ở dòng này rồi mở quyền xem cho người ngoài nhóm)*
>
> `https://...`

## Nội dung cần quay (khoảng 3 phút, quay một mạch, không cắt ghép)

| Thời lượng | Nội dung | Ai nói |
|-----------|----------|--------|
| 0:00 – 0:20 | Giới thiệu team A4, bài toán: kiểm thử app Android Swag Labs bằng Appium + UiAutomator2 trên điện thoại thật (ATLSVB4103012319), chạy pytest. | Dương Tấn Dũng |
| 0:20 – 0:50 | Mở code: `tuan-05/test_login.py` — 3 bài đăng nhập (thành công, tài khoản bị khoá, để trống mật khẩu). Chỉ vào fixture `pm clear` và giải thích vì sao phải làm sạch app trước mỗi bài. | Dương Tấn Dũng |
| 0:50 – 1:30 | Mở `tuan-07/test_dang_xuat.py` — đăng xuất qua menu, gồm cả trường hợp huỷ (bấm Close) và trường hợp mở menu khi chưa đăng nhập. Chỉ vào chỗ dùng `WebDriverWait`. | Nguyễn Đình Chiến |
| 1:30 – 2:10 | Mở `tuan-08/test_webview.py` — mở menu → WEBVIEW → nhập URL → kiểm tra trang mở; giải thích trường hợp sai (URL `abc` báo lỗi) và cách kiểm tra trang đã nạp bằng DevTools của WebView. | Dương Đức Minh |
| 2:10 – 2:40 | Chạy tại chỗ: `pytest tuan-08 -v` trên máy thật (không dùng `time.sleep`), chỉ vào kết quả `3 passed`. | Vũ Văn Toàn |
| 2:40 – 3:00 | Mở `tuan-08/report.html` bằng trình duyệt, chỉ vào bảng 28 bài đều pass; chốt lại 3 chức năng và hướng phát triển. | Vũ Văn Toàn |

## Chuẩn bị trước khi quay

1. Điện thoại đã cắm USB, `adb devices` thấy `ATLSVB4103012319`, app Swag Labs đã cài.
2. Appium server đang chạy: `appium --port 4723`.
3. Đóng thông báo, bật chế độ không làm phiền để màn hình không bị che.
4. Quay màn hình máy tính (OBS / PowerPoint Record) + quay luôn màn hình điện thoại nếu được.
5. Nhớ quay phần mở `report.html` để thấy báo cáo là một file duy nhất, mở được bằng trình duyệt.
