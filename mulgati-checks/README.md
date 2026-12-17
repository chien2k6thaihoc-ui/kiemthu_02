# Kiểm tra trang công khai Mulgati

Bộ kiểm tra ban đầu bám theo tiêu đề Jira. Chạy tuần tự bằng Python và chỉ gửi GET đến Mulgati.

| Jira | Kiểm tra tự động |
| --- | --- |
| MUL-1 | Biểu mẫu có email, mật khẩu và nút gửi. |
| MUL-2 | Phiên khách mới có trạng thái giỏ trống. |
| MUL-3 | Từ khóa loafer có sản phẩm liên quan. Từ khóa giả hiển thị trạng thái không tìm thấy. |
| MUL-4 | Tiêu đề trang chi tiết khớp tên thẻ sản phẩm lấy từ danh mục. |
| MUL-5 | Trang chủ có liên kết Giày da nam. Trang đích có tiêu đề đúng và thẻ sản phẩm. Danh mục không tồn tại trả 404 và thông báo. |
| MUL-6 | Biểu mẫu tra đơn có trường tên, số điện thoại và nút tìm. |
| MUL-7 | Trang hệ thống cửa hàng có tiêu đề đúng. |
| MUL-9 | Trang khuyến mại có tiêu đề và thẻ sản phẩm. Ca này phụ thuộc dữ liệu chiến dịch công khai. |

Chạy trong PowerShell từ thư mục gốc repo.

```powershell
python -m pip install -r mulgati-checks/requirements.txt
python -m unittest discover -s mulgati-checks -v
```

Xem kết quả từng ca trong bước Run public page checks của GitHub Actions. Khi một ca lỗi, kiểm tra thông báo assertion hoặc mã HTTP trước khi kết luận. Website thật có thể thay đổi dữ liệu hoặc giới hạn truy cập.

Phạm vi hiện tại là phản hồi HTTP và HTML. Bộ này chưa bao phủ thao tác trình duyệt, đổi ngôn ngữ (MUL-8), responsive (MUL-10), đổi phân loại, sửa giỏ hay gửi dữ liệu đăng nhập và tra đơn. Kiểm tra tên trường tra đơn theo HTML thực tế. Kiểm tra giỏ trống không xác minh thao tác thanh toán.
