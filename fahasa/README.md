# Fahasa • Nhóm 2

## Chạy từ thư mục chứa fahasa và .github

Trong PowerShell, dùng Python 3.12 trở lên.

```powershell
python -m pip install -r fahasa/requirements.txt
python -m unittest discover -s fahasa/tests -p test_aio.py -v
python fahasa/run.py
```

Lệnh thứ hai kiểm tra cấu trúc 10 CSV và 60 mã ca. Lệnh cuối kiểm tra HTML công khai. Kết quả được in theo từng ca. Mã thoát 0 khi tất cả đạt, 1 khi có lỗi, 2 khi bị giới hạn truy cập. Actions ghi cảnh báo khi bị chặn, lưu thống kê vào Summary và log trong artifact. Luôn đọc dòng Website để biết số PASS và SKIP.

Khi gặp trang xác minh, có thể kiểm tra ngoại tuyến bằng các trang HTML công khai mà nhóm đã lưu hợp lệ từ trình duyệt. Tạo thư mục html bên cạnh fahasa. Lưu từng trang ở dạng HTML vào đúng tên bên dưới, chỉ dùng trang công khai trong phiên khách, tránh lưu thông tin tài khoản. Chạy `python fahasa/run.py --html html`. Thiếu file sẽ ghi SKIP. Kết quả chỉ mô tả bản HTML tại thời điểm lưu. Không đưa bản lưu cá nhân lên GitHub.

| Tệp | Địa chỉ |
|---|---|
| index.html | https://www.fahasa.com/ |
| nha-gia-kim-tai-ban-2025.html | https://www.fahasa.com/nha-gia-kim-tai-ban-2025.html |
| cau-hoi-thuong-gap.html | https://www.fahasa.com/cau-hoi-thuong-gap |
| huong-dan-dat-hang.html | https://www.fahasa.com/huong-dan-dat-hang |
| phuong-thuc-van-chuyen.html | https://www.fahasa.com/phuong-thuc-van-chuyen |
| doi-tra-hang.html | https://www.fahasa.com/doi-tra-hang |

## Nhập AIO Tests

Trong dự án Jira mới của nhóm, mở AIO Tests → Cases → Import cases → Classic and BDD. Chọn từng CSV UTF-8 trong thư mục aio, dấu phân cách phẩy. Mỗi dòng là một ca có một bước tổng hợp và một kết quả mong đợi.

1. Map Existing Case ID và Title. Map Precondition vào trường điều kiện trước, Step vào bước thực hiện, Expected Result vào kết quả mong đợi và Tags vào thẻ nếu có. Điền thêm các trường bắt buộc riêng của dự án khi AIO yêu cầu.
2. Kiểm tra phần xem trước mỗi file có 6 ca và tiếng Việt đúng. Hoàn tất import và xem Jobs. Đối chiếu mã trong tiêu đề trước khi thử lại để tránh tạo trùng. AIO sinh mã mới sau import. Mã FHS là mã đối chiếu nội bộ.
3. Khi các ca đủ điều kiện chạy theo cấu hình dự án, mở Cycles → Create cycle → đặt tên → Add cases. Lọc theo tiền tố FHS-01 đến FHS-10 hoặc thẻ, chọn 6 ca cho từng chu kỳ hay gộp 60 ca vào cùng chu kỳ. Gán người chạy và xác nhận.
4. Tại Execution, ghi kết quả thực tế, môi trường, ảnh đã che dữ liệu và liên kết lỗi nếu có. Chỉ ghi Pass khi đã kiểm tra đầy đủ kết quả mong đợi. Ghi Blocked nếu thiếu quyền, tài khoản, dữ liệu cần thiết hoặc bị chặn. Xác minh tính năng tùy chọn trước khi đánh giá.

[Nhập ca từ Excel/CSV](https://aiosupport.atlassian.net/wiki/spaces/AioTests/pages/1999044652) · [Tạo cycle](https://aiosupport.atlassian.net/wiki/spaces/AioTests/pages/1970438178)

## Phạm vi

Đây là ma trận đề xuất theo website và các trang trợ giúp của Fahasa. Chưa có mã ticket hoặc điều kiện nghiệm thu được duyệt cho đề tài mới. Các ca về lọc, tài khoản và dữ liệu biên cần đối chiếu giao diện và quy tắc thực tế. Giỏ thử yêu cầu phiên cô lập được phép và dọn sau khi chạy. Dừng trước đặt đơn, thanh toán và gửi OTP thật.

Mỗi file có 6 ca, lần lượt về trang chủ, tìm kiếm, danh mục, chi tiết sách, giỏ hàng, tài khoản, FAQ, vận chuyển, đổi trả và responsive. Các hàm test_fhs_XX_YY đối chiếu mã FHS-XX-YY và kiểm tra một phần nội dung HTML thuộc 5 nhóm 01, 04, 07, 08, 09. Thao tác giao diện, dữ liệu người dùng và thiết bị cần chạy riêng theo ca. Các kết quả CI chưa được đồng bộ vào AIO.

## Chạy Selenium WebDriver

Cài Chrome và chạy từ thư mục gốc repo.

```powershell
python -m pip install -r fahasa/requirements-selenium.txt
python fahasa/tests/test_selenium.py
```

Thêm --headed để mở cửa sổ Chrome. Selenium Manager tìm ChromeDriver tương thích.
Bộ chạy có 6 ca cho 5 nhóm FHS. Ảnh được ghi vào fahasa-artifacts/selenium.
Mã thoát 2 biểu thị có ca SKIP vì hạn chế truy cập. GitHub Actions lưu log và ảnh riêng.
