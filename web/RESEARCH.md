# Nhóm 2 • Đối chiếu mã kiểm thử

## Bằng chứng nhóm 1

[Danh sách công khai](https://api.github.com/users/Trung927/repos?per_page=100) trả về hai repo. Phạm vi đếm là main tại các SHA trong liên kết, đọc tĩnh, không chạy mã của nhóm khác. Không thấy LICENSE ở hai cây nguồn, API không nhận diện giấy phép. Nhóm 2 viết mới toàn bộ mã. Không có căn cứ xác định lý do giảng viên cho điểm.

### kiem-thu

[Dependencies](https://github.com/Trung927/kiem-thu/blob/18308ddd3805785f619999e67064b13fdd02775c/requirements.txt) gồm selenium, pytest, pytest-html không khóa phiên bản. Python, tệp theo tuần. Có **16 định nghĩa test, 13 kịch bản phân biệt**. Với quy ước pytest mặc định, test.py không khớp test_*.py hay *_test.py. Đếm định nghĩa khác với kết quả chạy.

- [04](https://github.com/Trung927/kiem-thu/blob/18308ddd3805785f619999e67064b13fdd02775c/week-04/test_smoke.py) có 1 test_smoke mở webdriver.Chrome, so title rồi quit trong finally.
- [05](https://github.com/Trung927/kiem-thu/blob/18308ddd3805785f619999e67064b13fdd02775c/week-05/test_login.py) có 3 hàm test_login_* cho thành công, sai mật khẩu, sai tên. Fixture yield rồi quit, find_element theo ID/CSS, send_keys, click, assert URL và flash. [test.py](https://github.com/Trung927/kiem-thu/blob/18308ddd3805785f619999e67064b13fdd02775c/week-05/test.py) lặp 3 trường hợp, có helper open_login, login, get_flash_message và đo thời gian.
- [06](https://github.com/Trung927/kiem-thu/blob/18308ddd3805785f619999e67064b13fdd02775c/week-06/test_input_keys.py) có 5 method của unittest.TestCase TestInputAndSpecialKeys, kiểm tra Enter, Tab, Up, nhập/xóa 123 và tăng 100 lên 101. assertEqual và helper assert_key_result. Có chỉ dẫn python -m pip install selenium pytest và python -m pytest -v week-06/test_input_keys.py.
- [07](https://github.com/Trung927/kiem-thu/blob/18308ddd3805785f619999e67064b13fdd02775c/week-07/test_download.py) có 4 ca về implicit wait, phần tử ẩn, render muộn và pytest.raises(TimeoutException). Tên file dễ gây hiểu nhầm về tải xuống. WebDriverWait kiểm tra hiện diện, hiển thị hoặc loading biến mất.
- Chưa thấy Page Object, tham số hóa theo bảng, bộ giá trị biên có hệ thống, hook tự chụp lỗi hay workflow trong [cây mã](https://github.com/Trung927/kiem-thu/tree/18308ddd3805785f619999e67064b13fdd02775c). Cài pytest-html chưa chứng minh tự xuất báo cáo. [Lịch sử](https://github.com/Trung927/kiem-thu/commits/main/) có merge #21–24 từ NammBinz, nhánh t07-nam, t07-trung, week-07. Không quy các PR nguồn đó thành PR mở trực tiếp trên fork.

### website-nike-online

[CI](https://github.com/Trung927/website-nike-online/blob/a7958416fdee7cda3fea3b6f76fbeaa314133d78/.github/workflows/ci.yml) trên Ubuntu, Python 3.11, pip install requests, compileall rồi python -m unittest -v và chạy script riêng. Push, PR và dispatch, quyền đọc, timeout 20 phút. Có [run thành công](https://github.com/Trung927/website-nike-online/actions/runs/48450843290). Không có bước tải HTML hay ảnh trong YAML. [PR](https://github.com/Trung927/website-nike-online/pulls?q=is%3Apr) theo sprint-1 (đăng ký, giỏ, COD) và sprint-2 (quyền, kho, CI).

**17 method unittest** gồm [4 về chiết khấu](https://github.com/Trung927/website-nike-online/blob/a7958416fdee7cda3fea3b6f76fbeaa314133d78/test_business_rules.py) (0, âm, làm tròn, 20%), [5 phân quyền](https://github.com/Trung927/website-nike-online/blob/a7958416fdee7cda3fea3b6f76fbeaa314133d78/test_sprint2_permissions.py), [8 về tồn kho](https://github.com/Trung927/website-nike-online/blob/a7958416fdee7cda3fea3b6f76fbeaa314133d78/test_sprint2_stock.py) (âm, phân số, boolean, chuỗi, lý do ngắn). Có kiểm tra biên và phân lớp dữ liệu. **5 script tích hợp riêng** dùng requests/assert, nhiều điều kiện trong một luồng, không cộng mỗi assert thành một test. Xem [API](https://github.com/Trung927/website-nike-online/blob/a7958416fdee7cda3fea3b6f76fbeaa314133d78/test_api.py), [COD](https://github.com/Trung927/website-nike-online/blob/a7958416fdee7cda3fea3b6f76fbeaa314133d78/test_sprint1_cod.py), [staff](https://github.com/Trung927/website-nike-online/blob/a7958416fdee7cda3fea3b6f76fbeaa314133d78/test_staff.py), [điện thoại và thành viên](https://github.com/Trung927/website-nike-online/blob/a7958416fdee7cda3fea3b6f76fbeaa314133d78/test_v41.py), [giá flash và kho](https://github.com/Trung927/website-nike-online/blob/a7958416fdee7cda3fea3b6f76fbeaa314133d78/test_v43.py). Kiểm tra HTTP status, JSON, quyền và trạng thái dữ liệu. Có SQLite, thư mục tạm, subprocess và session. Không cần trình duyệt cho các ca này.

|Kỹ thuật|File nguồn ở trên|Ưu điểm|Hạn chế|Quyết định|Áp dụng|
|---|---|---|---|---|---|
|Fixture|05/test_login.py|Dọn phiên|Lặp theo file|Áp dụng|Context riêng mỗi ca|
|Đợi theo trạng thái|07/test_download.py|Chịu tải chậm|Trộn kiểu chờ dễ khó đoán timeout|Cải tiến|Locator và expect tự thử lại|
|Dữ liệu âm|05/test.py|Rõ thông báo|Trùng ca|Cải tiến|Bảng giá trị email, không submit|
|Kiểm tra biên|test_business_rules.py|Bắt lỗi tại 0|Không biết luật giá nội bộ|Áp dụng|Biên rỗng của required|
|CI theo sự kiện|ci.yml|Tự hồi quy|Thiếu artifact|Cải tiến|Smoke tuần tự, trace khi lỗi|
|Ghi đơn và kho|test_sprint1_cod.py|Xác minh trọn luồng|Cần DB cô lập|Không phù hợp|Chỉ đọc giỏ khách|

## Hiện trạng nhóm 2

[main a905fec](https://github.com/chien2k6thaihoc-ui/kiemthu_02/tree/a905fec) có README, ảnh, script ADB, tuan-04 đến 09. Đếm git grep 'def test_' được 30 dòng kể cả thi_nghiem_wait.py. Có smoke, login, sort, cart, scroll, logout và WebView. [Requirements](../tuan-06/requirements.txt) dùng Appium-Python-Client, selenium và pytest. [Fixture gốc](../conftest.py) quản lý màn hình qua ADB. Không dùng lại fixture thiết bị cho web. Chưa thấy CI trên main này. Giữ các bài cũ, bổ sung web độc lập, khóa dependency, tách smoke, chạy rồi mới tạo PR.

## Chọn công nghệ

Cả ba có thể chạy UI trên Windows và CI. Đánh giá độ dễ học và bảo trì dưới đây theo bối cảnh nhóm.

|Lựa chọn|Học và bảo trì|Ổn định và debug|CI và báo cáo|
|---|---|---|---|
|[Selenium](https://www.selenium.dev/documentation/webdriver/waits/) + pytest|Quen Python nhất, tận dụng kiến thức nhóm 1|Tự viết explicit wait và hook ảnh|Cần ghép pytest-html, cấu hình driver|
|[Cypress](https://docs.cypress.io/app/core-concepts/retry-ability)|Runner trực quan, cần học chuỗi lệnh JS|Thử lại truy vấn, xem từng bước|Có chế độ CLI và reporter|
|[Playwright Test](https://playwright.dev/docs/ci)|Học async/await, tách khỏi ADB|Tự chờ, context sạch, trace và nhiều engine|HTML, JUnit, Actions trong cùng bộ công cụ|

Chọn Playwright Test JavaScript vì cần chẩn đoán trang thật thay đổi và dễ tái tạo bằng npm ci. Ba file spec nhỏ dùng chung store.js, chưa cần class Page Object riêng.
