# Nhóm 2 • Kiểm thử web Mulgati

[Ca kiểm thử](CASES.md) · [Nghiên cứu và lựa chọn](RESEARCH.md) · [GitHub Actions](https://github.com/chien2k6thaihoc-ui/kiemthu_02/actions/workflows/mulgati.yml)

## Windows PowerShell

Cài Node.js (CI dùng 24, máy thử dùng 26). Từ thư mục gốc repo chạy lần lượt

```powershell
Set-Location web
npm.cmd ci
npx.cmd playwright install chromium firefox
npm.cmd run smoke
```

Chọn **một** lệnh theo nhu cầu để hạn chế truy cập website thật.

|Mục tiêu|Lệnh|
|---|---|
|Một ca| `npm.cmd test -- -g CAT01` |
|Nhóm tìm kiếm| `npm.cmd test -- search.spec.js` |
|Danh mục và chi tiết| `npm.cmd test -- catalog.spec.js` |
|Giỏ và tài khoản| `npm.cmd test -- guest.spec.js` |
|Toàn bộ trên Chromium| `npm.cmd test` |
|Smoke Firefox| `npm.cmd run cross` |
|Quan sát một ca| `npm.cmd test -- -g NAV01 --headed` |
|Xem kết quả lần gần nhất| `npx.cmd playwright show-report` |

Không cần Android, ADB, tài khoản hoặc biến bí mật. Mỗi test dùng context mới. [store.js](tests/store.js) giới hạn phương thức GET/HEAD, chặn media, một số dịch vụ theo dõi và điều hướng chính ngoài tên miền. Không sửa user agent, CAPTCHA hoặc cờ của website. Dùng 1 worker, 0 retry. Không chạy nhiều terminal cùng lúc. Dừng nếu gặp 429 hoặc trang xác minh.

## Đọc kết quả

Console in HTTP và URL. HTML ở playwright-report/index.html, JUnit ở test-results/results.xml. Khi FAIL mở ca màu đỏ trong HTML để xem ảnh và trace, hoặc dùng `npx.cmd playwright show-trace "đường-dẫn-tới-trace.zip"`. Sao lưu trước lần chạy sau. SKIP có lý do trong báo cáo, không tính PASS. Không đưa trace lên kho mã do có thể chứa cookie phiên khách.

Kiểm tra lỗi kết nối/DNS và HTTP trước, tiếp đó xem DOM và network. Nếu sản phẩm thay đổi, so tên và liên kết của thẻ được bấm với trang đích. Nếu locator trỏ sai, sửa locator. Chỉ kết luận lỗi website sau khi đối chiếu thủ công cùng điều kiện và loại trừ giới hạn automation.

[Workflow](../.github/workflows/mulgati.yml) chạy smoke Chromium khi push hoặc PR, dùng chung một nhóm concurrency. Bash bật pipefail nên tee không che mã lỗi. Mở run → Artifacts để tải log, HTML và test-results trong 5 ngày. Khi workflow đã có trên nhánh mặc định, vào Actions → Mulgati public UI → Run workflow để chạy toàn bộ Chromium. Chưa xác minh dispatch trước khi merge. Không tự merge.
