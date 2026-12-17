# Kiểm tra trang công khai Mulgati

Bộ kiểm tra ban đầu bám theo tiêu đề Jira. Chạy tuần tự bằng Python và chỉ gửi GET đến Mulgati.

| Jira | Kiểm tra tự động |
| --- | --- |
| MUL-3 | Từ khóa loafer có sản phẩm liên quan. Từ khóa giả hiển thị trạng thái không tìm thấy. |
| MUL-4 | Tiêu đề trang chi tiết khớp tên thẻ sản phẩm lấy từ danh mục. |
| MUL-5 | Trang chủ có liên kết Giày da nam. Trang đích có tiêu đề đúng và thẻ sản phẩm. |

Chạy trong PowerShell từ thư mục gốc repo.

```powershell
python -m pip install -r mulgati-checks/requirements.txt
python -m unittest discover -s mulgati-checks -v
```

Xem kết quả từng ca trong bước Run public page checks của GitHub Actions. Khi một ca lỗi, kiểm tra thông báo assertion hoặc mã HTTP trước khi kết luận. Website thật có thể thay đổi dữ liệu hoặc giới hạn truy cập.

Phạm vi hiện tại là phản hồi HTTP và HTML. Thao tác bằng trình duyệt, đổi phân loại, giỏ hàng và tiêu chí nghiệm thu chi tiết vẫn cần xác minh.
