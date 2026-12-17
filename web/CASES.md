# Ma trận hồi quy • Nhóm 2

Điều kiện chung là phiên khách mới, Internet truy cập được [Mulgati](https://www.mulgati.com/), trình duyệt cài theo [README](README.md). Không gửi thông tin tài khoản. P1 là luồng chính, P2 là kiểm tra bổ sung. Cột cuối ghi kết quả Chromium trên Windows ngày 17/12/2026.

|ID|Mục tiêu|Điều kiện bổ sung và dữ liệu|Các bước|Kỳ vọng và assertion|Ưu tiên|File|Trạng thái|
|---|---|---|---|---|---|---|---|
|NAV01|Smoke điều hướng|Desktop 1440|Mở /, bấm Giày da nam|Title Mulgati, URL /collections/giay-da-nam, h1 đúng, có thẻ sản phẩm visible|P1|[catalog](tests/catalog.spec.js)|PASS|
|PDP01|Danh mục → chi tiết|Có sản phẩm đầu tiên|Đọc aria-label và href, bấm thẻ|URL và h1 khớp, giá hiện có số khác 0 và ký hiệu đồng, ảnh đúng tên có naturalWidth > 0|P1|[catalog](tests/catalog.spec.js)|PASS|
|CAT01|Xếp giá tăng|Ít nhất 3 giá|Chọn price-ascending, chờ GET sortby|HTTP OK, đúng lựa chọn, mọi giá đang hiển thị dương và không giảm|P1|[catalog](tests/catalog.spec.js)|PASS|
|CART01|Smoke giỏ mới|Chưa thêm hàng|Mở /cart|Thông báo Giỏ hàng của bạn đang trống. hiển thị|P1|[guest](tests/guest.spec.js)|PASS|
|ACC01|Form đăng nhập|/account/login|Điền lần lượt rỗng, abc, qa@example.org|Password có type password, validity lần lượt valueMissing, typeMismatch, valid|P2|[guest](tests/guest.spec.js)|PASS|
|ACC02|Form tạo tài khoản|/account/register|Điền rỗng, abc, qa@example.org|Cùng 3 kiểm tra validity và kiểu password như ACC01|P2|[guest](tests/guest.spec.js)|PASS|
|SEA01|Gửi truy vấn di động|Khung tìm kiếm hoạt động, 390×844|Mở trang chủ, bấm tìm, nhập loafer, Enter|Không tràn ngang, aria-hidden=false, URL /search chứa q đúng|P1|[search](tests/search.spec.js)|SKIP • Blocked|
|SEA02|Gửi truy vấn không khớp|Khung hoạt động, 1440×844|Mở trang chủ, bấm tìm, nhập zzqa849123, Enter|Không tràn ngang, khung mở, URL /search có q đúng|P2|[search](tests/search.spec.js)|SKIP • Blocked|
|RES01|Tìm có kết quả|390×844, còn loafer|GET /search?type=product&q=loafer|Không tràn, title có từ khóa, nhãn thẻ đầu khớp loafer|P1|[search](tests/search.spec.js)|PASS|
|RES02|Tìm không có kết quả|1440×844, zzqa849123|GET /search với type=product và q như trên|Title có từ khóa, không tràn, hiện thông báo không tìm thấy, 0 thẻ visible|P2|[search](tests/search.spec.js)|PASS|

ACC dùng phân lớp hợp lệ/sai cú pháp và biên độ dài 0 của trường bắt buộc. Kiểm tra HTML phía trình duyệt chưa đánh giá xác thực máy chủ. RES kiểm tra riêng trang kết quả, không chứng minh SEA hoạt động. Viewport di động không thay thế điện thoại thật.

## Nhật ký và giới hạn

- Chromium lần đầu 5 đạt, 3 lỗi. CAT01 chờ sai URL vì trang dùng AJAX. Đã kiểm tra trace, chuyển sang chờ phản hồi và so dãy giá. Chạy riêng CAT01 đạt. SEA01 chọn nhầm nút submit, đã đổi sang nút mở drawer.
- Khi tách trang kết quả, 8 đạt và 2 lỗi. Cả hai SEA vẫn có aria-hidden=true sau click. Mã trang chủ detectLighthouse xét HeadlessChrome và navigator.webdriver, đặt window.noPS. [main-scripts.js khảo sát](https://cdn.hstatic.net/themes/200000410665/1001506747/14/main-scripts.js?v=438) gọi Wanda.init có điều kiện. Phiên chạy thực tế ghi nhận noPS=false và webdriver=true. Chỉ skip khi cả hai đúng, giữ assertion cho phiên đủ điều kiện. Chưa kết luận lỗi người dùng thật.
- Chạy lại nhóm search cho 2 đạt, 2 bỏ qua. Firefox chỉ chạy NAV01 và CART01, cả hai đạt. [Push smoke trên Actions](https://github.com/chien2k6thaihoc-ui/kiemthu_02/actions/runs/50062856466) thành công và có artifact.
- Đã thấy lọc thương hiệu, giá và màu trên danh mục, size và thông tin màu trên chi tiết. Chưa xác minh tương tác lọc hay đổi biến thể. Không coi là PASS.
- **Blocked** thêm, sửa, xóa giỏ và giao diện checkout vì chưa xác minh khả năng dọn phiên và không có giỏ thử an toàn. **Ngoài phạm vi** gửi đăng nhập/đăng ký, liên hệ, đặt hàng, thanh toán, thử tải và vượt bảo vệ.
