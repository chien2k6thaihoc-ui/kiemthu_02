# BÁO CÁO PHÂN TÍCH NHÓM 1 — Kiểm thử phần mềm

Phạm vi: 2 repo local, không clone lại, không sửa gì trong repo.

| Repo | Đường dẫn | Remote | File tracked | Commit |
|---|---|---|---|---|
| A — "kiem-thu" | `D:\Projects\_recon\kiem-thu` | `github.com/Trung927/kiem-thu` | 24 | 41 (23 merge commit) |
| B — "website-nike-online" | `D:\Projects\_recon\website-nike-online` | `github.com/Trung927/website-nike-online` | 42 | 12 (2 merge PR + 2 tag) |

## 0. Phương pháp — đã CHẠY THẬT, không chỉ đọc

| Lệnh đã chạy | Kết quả thực tế |
|---|---|
| `python -m pytest week-04 -v` | `1 passed in 64.57s` |
| `python -m pytest week-05/test_login.py week-06 week-07 -v` | `12 passed in 134.48s` |
| `python -m pytest --collect-only -q` (repo A) | `13 tests collected` — **KHÔNG phải 16** |
| `python week-05/test.py` | exit 0, **không in gì** → file chết |
| `python -m pytest week-05` (lần chạy lại) | `2 failed, 1 passed` — `urllib3.exceptions.ReadTimeout` → **flaky** |
| `python -m unittest -v test_business_rules test_sprint2_permissions test_sprint2_stock` (repo B) | `Ran 17 tests in 0.674s / OK` |
| `python test_api.py` | `PASS: auth, RBAC, cart, ... cancel/restock` |
| `python test_sprint1_cod.py` | `PASS 1/3, 2/3, 3/3` |
| `python test_staff.py` | `PASS STAFF: ...` |
| `python test_v41.py` | **FAIL** `UnicodeDecodeError: 'charmap' codec ... byte 0x90 in position 413` |
| `$env:PYTHONUTF8=1; python test_v41.py` | `PASS V4.1: ...` (chỉ pass khi bật UTF-8 mode) |
| `python test_v43.py` | `PASS V4.3: ...` |
| GitHub API `actions/runs` repo B | `total_count=4`, cả 4 `conclusion: success` |

## 1. Trả lời 25 câu hỏi

### 1.1 Nhóm câu hỏi về công nghệ & cấu trúc (Q1–Q7)

| # | Câu hỏi | Kết luận | Bằng chứng (path:line + trích) |
|---|---|---|---|
| 1 | Ngôn ngữ | Python (cả 2). A: Python + Markdown/pptx. B: Python + HTML/CSS/JS + `.bat`/`.sh` | `kiem-thu/README.md:8-11` → `- Python / - Selenium / - Pytest`; `website-nike-online/server.py:5` `import os, sys, json, re, time, hashlib, hmac, secrets, sqlite3, ...` |
| 2 | Framework test | A: **pytest** (+1 file `unittest`). B: **unittest** (stdlib) + script thuần. B **không có pytest** | A `week-06/test_input_keys.py:4` `import unittest`; A `week-05/test_login.py:1` `import pytest`; B `test_business_rules.py:1` `import unittest`; grep `pytest` trong toàn repo B = **0 hit** |
| 3 | Thư viện + version | A: `selenium`, `pytest`, `pytest-html` — **KHÔNG pin version**. B: **không có requirements.txt**; chỉ `requests` (tuỳ chọn) + stdlib | `requirements.txt:1-3` (không có dấu `==`); `git ls-files` repo B không có `requirements/pyproject/Pipfile`; `README.md` (B) "… các script `test_*.py` dùng thư viện tùy chọn `requests`" |
| 4 | Cấu trúc thư mục | A: phẳng theo tuần `week-04..07/{test_*.py, notes.md, image/}`. B: 1 server + 3 html + 4 js + 8 ảnh + 9 file test ở root + `.github/workflows` | A: `week-04/test_smoke.py`, `week-05/{test.py,test_login.py,testcases.md}`, `week-06/test_input_keys.py`, `week-07/test_download.py`; B: `server.py` (771 dòng), `js/{shop,auth,admin,common}.js`, `test_*.py` ×9 |
| 5 | Số test case thật | **A: 16 hàm test / 5 file — nhưng chỉ 13 được pytest collect & chạy.** **B: 17 test method (unittest) + 5 script tuần tự (71 câu assert).** Tổng **33 hàm test / 13 file** | `pytest --collect-only -q` → `13 tests collected in 0.36s`; `python -m unittest` → `Ran 17 tests ... OK`; assert: A `test_smoke 1, test.py 6, test_login 6, test_input_keys 8, test_download 3`; B `test_api 12, sprint1_cod 11, staff 11, v41 23, v43 14` |
| 6 | Chức năng được kiểm thử | A: title trang, login (đúng/sai pass/sai user), phím Enter/Tab/ArrowUp, input number + clear + tăng 100→101, implicit/explicit/presence wait, bắt TimeoutException. B: register/login/RBAC, cart, address, wishlist, order, delivery, COD, return/RMA, review, chat, ticket, PO, coupon, content, cancel+restock, flash-sale price, stock-adjust validation, membership tier, phone rule, soft-delete | A `week-05/testcases.md:1-93` (3 TC login); B `test_api.py:65` `print('PASS: auth, RBAC, cart, address, wishlist, order, delivery, COD, RMA, review, chat, PO, coupon, content, ticket, cancel/restock')` |
| 7 | Cách phân chia test case | A: **theo tuần/buổi lab** (week-04…07). B: **theo sprint + user story** (sprint1 COD, sprint2 permissions/stock, v41/v43 = regression theo phiên bản) | A 4 thư mục `week-04..week-07`; B `test_sprint1_cod.py:1` `"""Sprint 1: regression test for checkout COD...`; `test_sprint2_permissions.py:1` `"""US-S2-01: kiểm thử RBAC STAFF/ADMIN...`; `test_v43.py:1` `"""V4.3 regression tests: FDD extensions...` |

### 1.2 Nhóm câu hỏi về kỹ thuật automation (Q8–Q20)

| # | Câu hỏi | Kết luận | Bằng chứng |
|---|---|---|---|
| 8 | Naming | File `test_*.py` (A còn `test.py` — sai pattern, xem Q24). Hàm `test_snake_case`. Class chỉ có ở A/week-06: `TestInputAndSpecialKeys`; B: `FlashSalePriceTests`, `PermissionsSprint2Test`, `StockAdjustmentSprint2Test`. Script B đặt tên `test_*.py` nhưng nội dung là script tuần tự | A `week-06/test_input_keys.py:16` `class TestInputAndSpecialKeys(unittest.TestCase):`; A `week-06/test_input_keys.py:49` `def test_enter_key_is_detected(self):`; B `test_sprint2_stock.py:12` `class StockAdjustmentSprint2Test(unittest.TestCase):`; B `test_v41.py:1` là docstring script, không có class/hàm test |
| 9 | Khởi tạo / đóng browser | **A (3 kiểu khác nhau):** fixture `yield`+`quit`; `setUp/tearDown`; `try/finally`. B: **không có browser** | A `week-07/test_download.py:10-16` `@pytest.fixture def driver(): driver = webdriver.Chrome() ... yield driver; driver.quit()`; A `week-06/test_input_keys.py:18-24` `def setUp(self): self.driver = webdriver.Chrome()` … `def tearDown(self): self.driver.quit()`; A `week-04/test_smoke.py:8,15-17` `try:` … `finally: driver.quit()` |
| 10 | Tìm phần tử HTML | A: `By.ID`, `By.CSS_SELECTOR`, `By.TAG_NAME`. Không dùng XPath, không POM. B: **không có selector nào** — chỉ so khớp chuỗi trong source JS/HTML | A `week-05/test_login.py:23-27` `By.ID, "username"` / `By.ID, "password"` / `By.CSS_SELECTOR, "button[type='submit']"`; A `week-06/test_input_keys.py:52` `By.TAG_NAME, "body"`; A `week-07/test_download.py:24` `By.CSS_SELECTOR, "#start button"`; B `test_v41.py:81-82` `auth=(ROOT/'js/auth.js').read_text(); ... assert 'data-phone' in auth and 'isValidPhone' in auth` |
| 11 | Thao tác tự động | `send_keys`, `click`, `clear`, phím đặc biệt `Keys.ENTER/TAB/ARROW_UP`, click vào `body` để lấy focus | A `week-06/test_input_keys.py:53-54` `body.click(); body.send_keys(Keys.ENTER)`; A `week-06/test_input_keys.py:85` `number_field.send_keys(Keys.ARROW_UP)`; A `week-05/test.py:41-43` `send_keys(...)` ×2 rồi `click()` |
| 12 | Assertion PASS/FAIL | A: `assert`, `assertEqual`, `assertTrue`, `assertRaises`, `pytest.raises` — assert dạng "substring in text" là chính. B: `assert` trên HTTP `status_code`/`r.ok` + `assertEqual/assertIn/assertTrue/assertIsNotNone/assertRaises` trên DB | A `week-06/test_input_keys.py:40` `self.assertEqual(actual, expected)`; A `week-05/test_login.py:33` `assert "/secure" in driver.current_url`; A `week-07/test_download.py:67` `with pytest.raises(TimeoutException):`; B `test_sprint2_stock.py:73` `self.assertEqual(before,self.snapshots(con),'Không được ghi kho/log/audit khi dữ liệu sai')`; B `test_v43.py:28` `assert r.status_code==403,(what,r.status_code,r.text)` |
| 13 | Page Object Model | **KHÔNG có** ở cả 2. A chỉ có 3 hàm helper ở `week-05/test.py`, và bị copy-paste sang file khác thay vì tái sử dụng | A `week-05/test.py:31-50` `def open_login(driver)` / `def login(driver, username, password)` / `def get_flash_message(driver)` — nhưng `week-05/test_login.py` không dùng lại, viết lại toàn bộ inline (`test_login.py:18-35`) |
| 14 | Data-driven Testing | **KHÔNG có** — 0 `@pytest.mark`, 0 `parametrize`. B có 1 vòng `for` trên list dữ liệu điện thoại (bảng dữ liệu mức script, không phải DDT của framework) | grep `parametrize` + `@pytest.mark` trên repo A = **0 hit**; B `test_v41.py:28` `bad=['','123456789','091234567','09123456789','0012345678','0212345678','09abc45678','0987654321 ', '+84912345678']` rồi `for i,p in enumerate(bad):` (line 30) |
| 15 | Fixture/helper dùng chung (`conftest.py`) | **KHÔNG có `conftest.py` ở cả 2.** Fixture `driver` bị lặp 3 lần; B lặp helper ở 5 script | `Get-ChildItem -Recurse -Filter conftest.py` = rỗng; A fixture trùng: `week-05/test.py:18-28`, `week-05/test_login.py:7-13`, `week-07/test_download.py:10-16`; B `test_api.py:10` `def go(...)`, `test_staff.py:16` `def call(...)`, `test_v41.py:11` `def call(...)`, `test_v43.py:17` `def action(...)` — 4 bản copy |
| 16 | Dữ liệu hợp lệ / không hợp lệ | **Có, cả 2.** A: login đúng, sai mật khẩu, sai username. B: rất nhiều ca invalid | A `week-05/testcases.md:15-93` (TC1 hợp lệ, TC2/TC3 không hợp lệ); B `test_v41.py:28` (9 số điện thoại sai), `test_sprint2_stock.py:75-89` (`-1`, `2.5`, `True`, `'hai'`, `'  a '`, `'     '`) |
| 17 | Giá trị biên | **Có một phần.** A: biên nhỏ (100→101, clear về rỗng). B: làm tròn half-up, 0%, âm; biên hạng thành viên 5tr/10tr/20tr; thiếu ca `price<=0` | A `week-06/test_input_keys.py:83-87` `send_keys("100")` + `ARROW_UP` → `"101"`; B `test_business_rules.py:8-9` `price_after_flash(105, 50) == 53`; `test_business_rules.py:11-13` `-1` → `ValueError`; `test_business_rules.py:15-16` `0` → nguyên giá; B `test_v41.py:49` `for count,expected in [(2,'Silver'),(2,'Gold'),(3,'VIP')]:`; **thiếu**: không test `price_vnd <= 0` dù nhánh có trong `business_rules.py:4` |
| 18 | Timeout / phần tử tải chậm | **A: có, khá đầy đủ** (implicit, explicit, visibility, presence, invisibility, page-load timeout, bắt TimeoutException). **B: timeout HTTP + retry khởi động server** | A `week-06/test_input_keys.py:20-21` `set_page_load_timeout(20)` + `WebDriverWait(..., TIMEOUT)`; A `week-07/test_download.py:38` `EC.invisibility_of_element_located((By.ID, "loading"))`; A `week-07/test_download.py:65-68` `WebDriverWait(driver, 1)` + `pytest.raises(TimeoutException)`; B `test_sprint1_cod.py:26` `timeout=6`; `test_sprint1_cod.py:45-54` vòng 70 lần chờ server + `raise RuntimeError('Server did not start')` |
| 19 | Screenshot khi fail | **KHÔNG có** — không có `save_screenshot`/hook nào. Ảnh trong repo là ảnh chụp tay minh hoạ PASS của từng thành viên | grep `screenshot|save_screenshot` trên repo A = **0 hit**; `week-04/README.md:28-31` "Ảnh chụp màn hình kết quả chạy thành công … `tuan-04/anh/`" (ảnh tĩnh, không phải auto-capture) |
| 20 | Xuất report tự động | **KHÔNG có.** `pytest-html` được khai báo nhưng không nơi nào dùng `--html`; B chỉ `print()` | `requirements.txt:3` `pytest-html` nhưng grep `--html` = **0 hit**; A `.gitignore` có `report.html` (dòng `report.html`) → dự định làm nhưng chưa có code; B `test_api.py:65` `print('PASS: ...')`; `ci.yml` không có bước upload artifact |

### 1.3 Nhóm câu hỏi về quy trình (Q21–Q23)

| # | Câu hỏi | Kết luận | Bằng chứng |
|---|---|---|---|
| 21 | GitHub Actions | **A: KHÔNG có** (không có thư mục `.github`, GitHub API trả `total_count=0`). **B: CÓ, chạy thật 4 lần, 4/4 success** | B `.github/workflows/ci.yml:1` `name: Nike Online - CI (Sprint 2)`; `:34-35` `python -m unittest -v test_sprint2_permissions test_sprint2_stock`; `:45-46` `python test_api.py`; `:32` `python -m compileall -q server.py test_*.py`; `:17` `PYTHONUTF8: "1"`; A: `Test-Path .github` → `False` |
| 22 | Cài đặt & chạy | A: `pip install selenium pytest` rồi `python -m pytest`. README tuần 4 **sai đường dẫn** (`tuan-04/` trong khi thư mục là `week-04/`). B: `py server.py` → `http://127.0.0.1:8000`; test cần `pip install requests` | A `week-04/README.md:12` `python -m pip install selenium pytest`; `week-04/README.md:20` `python -m pytest tuan-04/test_smoke.py -v` ← sai path; B `README.md` mục "Cách chạy": `py server.py`, "Yêu cầu Python 3.9+, không cần pip install để chạy website"; `CHAY_WEB_WINDOWS.bat:1-9` |
| 23 | Branch / commit / PR | **A: hỗn loạn, không convention.** 41 commit, 23 merge commit; branch `t04-nam, t04-trung, t04-xuan, t05-nam, t05-trung, t06-nam, t07-nam, t07-trung, week-05, week-06, week-07`; message kiểu `Week-05: Finish - Nam`, `T05: Finish - Trung`, `update`, `Create Xuân.png`. Có merge PR #3→#24. **B: rất gọn.** 12 commit, 2 PR (#8 sprint-1, #9 sprint-2), Conventional Commits + mã user story, đúng chu trình TDD, có tag `v0.1-s1`, `v0.2-s2` | A `git log --merges` 23 dòng; `git log --all --format='%s'` có `Week-04 : Finish - Nam`, `Create Xuân.png`; B `git log --oneline`: `test(tdd): add failing flash sale tests` → `feat(tdd): implement flash sale price rule` → `refactor(tdd): reuse tested flash sale rule`; `ci(us-s2-03): add automated regression tests`; `git tag` → `v0.1-s1 v0.2-s2` |

### 1.4 Q24 — Lỗi/hạn chế kỹ thuật (bằng chứng từng dòng)

| # | Hạn chế | Bằng chứng |
|---|---|---|
| 1 | **A test một website của người khác** (`the-internet.herokuapp.com` — app demo của Sauce Labs), không test sản phẩm của nhóm → không kiểm soát dữ liệu, không test được code mình viết | `week-04/test_smoke.py:10` `driver.get("https://the-internet.herokuapp.com/")`; `week-05/test_login.py:20`, `week-06/test_input_keys.py:12`, `week-07/test_download.py:8` — cùng 1 host |
| 2 | **3 test là dead code**: file `week-05/test.py` không khớp pattern `test_*.py` của pytest, không có `if __name__ == "__main__"` → không bao giờ chạy | `pytest --collect-only -q` → `13 tests collected` (thiếu 3); `python week-05/test.py` → exit 0, không output; `week-05/test.py:1-99` không có block `__main__` |
| 3 | **Trùng lặp toàn bộ** 3 test login giữa `test.py` và `test_login.py` | `week-05/test.py:53,65,94` và `week-05/test_login.py:18,40,59` — cùng tên hàm, cùng dữ liệu `tomsmith`/`WrongPassword123`/`invalid_user` |
| 4 | **Test phụ thuộc mạng → flaky**: chạy lại `week-05` cho 2 fail `ReadTimeout` dù lần trước pass; không có retry, không self-host | đã chạy: lần 1 `12 passed`, lần 2 `2 failed, 1 passed in 346s` (`urllib3.exceptions.ReadTimeout`); `week-05/test_login.py:20` URL hard-code |
| 5 | **A không pin version** → selenium 4.50 vs 3.x khác API; `pytest-html` khai báo nhưng vô dụng | `requirements.txt:1-3` không có `==`; grep `--html` = 0 |
| 6 | **B: script tuần tự, không phải test case** — 1 fail là dừng cả luồng, không có PASS/FAIL theo từng case, không report | `test_api.py:16` `try:` bao trọn 60 dòng flow; `test_v41.py:21` `try:` bao trọn 66 dòng |
| 7 | **B: hard-code port** (dễ đụng nhau khi CI/parallel) | `test_api.py:4` `PORT=8107`; `test_v41.py:7` `PORT=8108`; `test_staff.py:6` `port='8115'`; `test_v43.py:7` `port='8143'` — trong khi `test_sprint1_cod.py:20-23` có `free_port()` nhưng không dùng lại |
| 8 | **B: test fail trên Windows** do `read_text()` không truyền `encoding='utf-8'` | `test_v41.py:81` `auth=(ROOT/'js/auth.js').read_text()` → `UnicodeDecodeError: 'charmap' codec ... position 413`; chỉ pass khi `PYTHONUTF8=1` (CI có set: `ci.yml:17`) |
| 9 | **B: assert trên source code minified** — kiểu "UI wiring test" rất giòn, sửa 1 ký tự là fail | `test_v41.py:82-86` `assert 'data-phone' in auth and 'isValidPhone' in auth`; `assert "['customer','staff','admin']" in admin_js`; `index.html` chỉ **12 dòng** (minified) |
| 10 | **B: test import server và monkey-patch global** — chạy được nhưng brittle, thứ tự test ảnh hưởng nhau | `test_sprint2_permissions.py:19-31` `cls.original_dbpath = server.DBPATH` … `server.DBPATH = cls.dbpath` … `server.db = tracked_db` |
| 11 | **A: assert yếu** — chỉ so substring thông báo và `in url`, không assert trạng thái DB/không assert element biến mất | `week-05/test_login.py:52-54` `assert "/login" in driver.current_url` + `assert "Your password is invalid!" in flash_message` |
| 12 | **A: không có `conftest.py`, fixture/helper copy-paste**, không POM → sửa locator phải sửa 3-4 nơi | `week-05/test.py:18`, `week-05/test_login.py:7`, `week-07/test_download.py:10` |
| 13 | A: file `test_download.py` **không có test download nào** — tên file sai nội dung | `week-07/test_download.py:18-68` toàn bộ là wait/exception, không có download |
| 14 | A: log rác bằng `print` + đo thời gian lẫn trong test; `import time` lặp 2 lần | `week-05/test.py:1` và `:10` `import time`; `:67` `print("\nBAT DAU TEST", flush=True)`; `:71,77,82,87` print từng bước |
| 15 | B: không có `requirements.txt`, không pin `requests`; README chỉ nói "tùy chọn" | `git ls-files` không có file requirements; B `README.md` "Các script `test_*.py` dùng thư viện tùy chọn `requests`" |
| 16 | B: `test_business_rules.py` không test nhánh `price <= 0` (nhánh `raise ValueError` đầu tiên) | `business_rules.py:4` `if price <= 0 or not (0 <= discount <= 100):` — test chỉ có `-1` (discount), không có price âm/0 |

### 1.5 Q25 — Kỹ thuật nhóm 2 có thể áp dụng (chi tiết ở mục 5)

Tóm tắt: (a) E2E HTTP với SQLite tạm + port động; (b) assert "không có side-effect" khi input sai; (c) TDD red→green→refactor có commit tương ứng; (d) CI compileall + tách bước theo suite + `PYTHONUTF8`; (e) đặt tên test theo mã user story để trace về FDD.

## 2. Giấy phép & nguồn gốc code

| Hạng mục | Kết quả |
|---|---|
| LICENSE repo A | **KHÔNG có LICENSE → mặc định "all rights reserved"** (`git ls-files` 24 file, không có `LICENSE/COPYING/NOTICE`) |
| LICENSE repo B | **KHÔNG có LICENSE → mặc định "all rights reserved"** (`git ls-files` 42 file, không có file license) |
| Header copyright / author trong code | **Không có** — grep `copyright|@author|nguồn|tham khảo` trên `*.py/*.js/*.html/*.md` cả 2 repo: 0 hit thực sự (chỉ trúng chữ "tham khảo" trong nội dung FAQ của `server.py:143`) |
| Dấu hiệu copy từ nguồn khác | **Không có dấu hiệu copy code kèm license/attribution.** Tuy nhiên: (1) toàn bộ test A nhắm vào app demo công khai `the-internet.herokuapp.com` của Sauce Labs mà không ghi nguồn; (2) chính nhóm **tự khai dùng AI** để viết/giải thích test |
| Khai báo dùng AI | A `week-04/notes.md:40` `## Sử dụng AI` … `:42` `Em có dùng AI để hỏi:`; A `week-05/notes.md:55` `### Nhật ký sử dụng AI hỗ trợ:` … `:61` "… giúp toàn bộ 3 bài test case chạy qua thành công (`3 passed`)" |
| Ảnh sản phẩm | B `README.md` (mục đầu): "Ảnh giày trong `assets/products/` là bộ ảnh minh họa gốc đã đóng gói cùng mã nguồn, không phải ảnh sản phẩm do Nike cung cấp" — có disclaimer, nhưng không nêu giấy phép ảnh |

## 3. KẾT LUẬN MẤU CHỐT (câu 4): Nhóm 1 có test UI bằng trình duyệt thật không?

**Có — nhưng chỉ ở repo `kiem-thu`, và test một website KHÔNG phải sản phẩm của nhóm. Sản phẩm thật `website-nike-online` có 0 test UI.**

Phân loại chính xác (đếm bằng `pytest --collect-only` + `unittest` + đọc code):

| Loại test | Số lượng | Ở đâu | Bằng chứng |
|---|---|---|---|
| **UI / browser thật (Selenium + Chrome)** | **13 test** (16 hàm viết, 3 dead) | 100% ở repo A, 100% nhắm `the-internet.herokuapp.com` | `week-04/test_smoke.py:6` `driver = webdriver.Chrome()`; collect: 13 tests; 0 test UI cho website Nike |
| **Unit / business-rule (in-process, không HTTP)** | **17 test method** | Repo B | `test_business_rules.py:5-16` (4); `test_sprint2_permissions.py:67-111` (5, gọi `server.data_action` trực tiếp); `test_sprint2_stock.py:75-120` (8, gọi `server.data_action` trực tiếp) |
| **API / integration thật (HTTP + server subprocess + SQLite tạm)** | **5 luồng script, 71 assert** | Repo B | `test_api.py:11` `r=s.post(url+'/api/action',...)`; `test_sprint1_cod.py:41` `subprocess.Popen([sys.executable, str(ROOT / 'server.py')]...`; `test_v43.py:17` `who.post(base+'/api/action',...)` |
| **UI "giả" bằng đọc source** | 6 assert (nằm trong test_v41) | Repo B | `test_v41.py:81-86` `read_text()` + `assert 'data-phone' in auth` |
| **Tổng** | **33 hàm test / 13 file** (13 UI + 17 unit + 5 flow API) | | |

Tỉ lệ: **39% test là UI thật (13/33), 52% là unit/business-rule (17/33), 15% là luồng API (5/33)** — nhưng nếu xét theo **sản phẩm của nhóm** thì tỉ lệ UI = **0%**, và 100% test UI đang chạy trên app demo của bên thứ ba.

## 4. 5 kết luận mấu chốt + 1 bằng chứng path:line mỗi kết luận

| # | Kết luận | Bằng chứng |
|---|---|---|
| 1 | **Nhóm 1 CÓ automation trình duyệt thật (Selenium 4 + Chrome), chạy được, PASS thật** — nhưng tuyệt đối không test sản phẩm của mình, mà test app demo `the-internet.herokuapp.com` | `kiem-thu/week-04/test_smoke.py:6` `driver = webdriver.Chrome()` → kết quả chạy: `1 passed in 64.57s`, `12 passed in 134.48s` |
| 2 | **Sản phẩm thật `website-nike-online` KHÔNG có một dòng test UI nào** (0 selenium/playwright). Toàn bộ kiểm thử sản phẩm là unit in-process + HTTP API | grep `selenium|playwright|webdriver` trong repo B = **0 hit**; `test_sprint2_stock.py:111` `result=server.data_action(con,self.admin,{...})` (gọi thẳng hàm Python, không qua UI/browser) |
| 3 | **Chất lượng kỹ thuật của repo B cao hơn hẳn repo A**: test DB tạm + port động, assert cả "không có side-effect", CI thật 4/4 xanh, TDD có commit đỏ→xanh→refactor | `test_sprint2_stock.py:64-73` `self.assertEqual(before,self.snapshots(con),'Không được ghi kho/log/audit khi dữ liệu sai')`; `.github/workflows/ci.yml:34-35`; GitHub API: `total_count=4`, `conclusion=success` ×4 |
| 4 | **Repo A có 16 hàm test nhưng chỉ 13 test được chạy**: 3 test login trong `week-05/test.py` là dead code (sai pattern tên file, không có `__main__`, trùng lặp 100% với `test_login.py`) | `pytest --collect-only -q` → `13 tests collected`; `python week-05/test.py` → exit 0, không output; `week-05/test.py:53` vs `week-05/test_login.py:18` |
| 5 | **Không có nền tảng kiểm thử chuyên nghiệp ở cả 2**: không POM, không DDT/`parametrize`, không `conftest.py`, không screenshot-on-fail, không report tự động (pytest-html khai báo nhưng chưa dùng), requirements không pin version, và test A flaky vì phụ thuộc mạng | `requirements.txt:1-3`; grep `conftest|parametrize|save_screenshot|--html` = **0 hit**; chạy lại `week-05` → `2 failed ... urllib3.exceptions.ReadTimeout` |

## 5. NÊN HỌC / NÊN CẢI TIẾN / KHÔNG PHÙ HỢP

### 5.1 NÊN HỌC từ nhóm 1

| Kỹ thuật | Vì sao đáng học | Bằng chứng |
|---|---|---|
| E2E HTTP với **SQLite tạm + port động**, không đụng dữ liệu thật | Test lặp lại được, không để lại rác, chạy song song an toàn | `test_sprint1_cod.py:20-23` `def free_port(): with socket.socket() as sock: sock.bind(('127.0.0.1', 0)); return sock.getsockname()[1]` + `:35-42` tạo DB temp rồi `subprocess.Popen` |
| Assert **"input sai không được thay đổi state"** (không chỉ assert lỗi 400) | Bắt được bug kiểu "báo lỗi nhưng vẫn trừ kho" — mạnh hơn assert status code | `test_sprint2_stock.py:64-73` `before=self.snapshots(con)` … `self.assertEqual(before,self.snapshots(con))` (snapshot = stock + stock_log + audit) |
| **TDD thật** với chuỗi commit đỏ → xanh → refactor | Chứng minh quy trình, không chỉ nói suông | `git log`: `test(tdd): add failing flash sale tests` → `feat(tdd): implement flash sale price rule` → `refactor(tdd): reuse tested flash sale rule` |
| Tách **business rule ra module thuần** để unit test nhanh | 4 test chạy trong 0.67s, không cần DB/HTTP | `business_rules.py:1-6` + `test_business_rules.py:5-16` |
| **CI thật** với bước syntax-check trước khi test + tách step theo suite + `PYTHONUTF8` | Fail sớm, log dễ đọc, tránh lỗi encoding trên Windows | `.github/workflows/ci.yml:32` `python -m compileall -q server.py test_*.py`; `:17` `PYTHONUTF8: "1"`; `:34-64` 6 bước test riêng |
| **Đặt tên theo mã user story** (`us-s1-01`, `us-s2-03`) | Trace được test ↔ yêu cầu FDD — điểm cộng khi bảo vệ đồ án | `git log`: `fix(us-s2-02): validate stock adjustment and audit`; `ci(us-s2-03): add automated regression tests` |
| Kỹ thuật **wait đúng chuẩn** (A) | Đúng lý thuyết: implicit vs explicit vs presence vs invisibility, không `time.sleep` | `week-07/test_download.py:30-68` (4 kiểu wait + bắt `TimeoutException`) |

### 5.2 NÊN CẢI TIẾN (nếu nhóm 1 muốn nâng điểm)

| # | Việc cần làm | Vì sao |
|---|---|---|
| 1 | **Viết test UI thật cho `website-nike-online`** (hiện 0 test UI cho sản phẩm) — ít nhất luồng register → add to cart → COD checkout → admin duyệt đơn | Sản phẩm mới là thứ giảng viên chấm |
| 2 | Thêm **POM + `conftest.py`** dùng chung fixture `driver`, bỏ copy-paste 3 bản | Sửa locator 1 nơi thay vì 3-4 nơi |
| 3 | Thêm **`pytest-html` thật** (`--html=reports/report.html`) + hook **screenshot on failure** | `pytest-html` đã khai báo nhưng chưa dùng; `.gitignore` đã có `report.html` |
| 4 | **Pin version** trong `requirements.txt`; thêm `requirements.txt` cho repo B | selenium 3 vs 4 khác API; hiện tại không tái lập được môi trường |
| 5 | Đổi `week-05/test.py` → `test_login_timing.py` (hoặc xoá) để pytest collect; xoá bản trùng | 3 test đang không bao giờ chạy |
| 6 | Tự host app test (docker/compose) hoặc `--reruns` cho test A | Test đang flaky vì phụ thuộc `herokuapp.com` |
| 7 | B repo: thay 4 port hard-code bằng `free_port()` đã có sẵn; thêm `encoding='utf-8'` cho `read_text()` | Tránh đụng port + tránh fail trên Windows |
| 8 | B repo: tách 5 script tuần tự thành test case có tên (pytest/unittest) để 1 fail không che hết | Hiện 1 assert fail = mất toàn bộ thông tin các case sau |

### 5.3 KHÔNG PHÙ HỢP / KHÔNG NÊN bắt chước

| Anti-pattern | Lý do | Bằng chứng |
|---|---|---|
| Test website của người khác rồi coi là "kiểm thử đồ án" | Không kiểm soát dữ liệu/version; không chứng minh code mình đúng | `week-04/test_smoke.py:10` |
| Commit ảnh chụp màn hình vào Git thay vì CI artifact | Phình repo, 23 merge commit cho ảnh; lịch sử nhiễu | `git log`: `Create Xuân.png`, `Week-07: Trung add image`, `T05: Trung them anh ket qua` |
| Assert trên **nội dung file JS/HTML minified** | Giòn: đổi 1 khoảng trắng là fail; không phải test hành vi | `test_v41.py:82-86`; `index.html` 12 dòng |
| Monkey-patch global của `server` (`server.DBPATH`, `server.db`) | Chạy tuần tự thì được, song song/đa file là hỏng; test phụ thuộc thứ tự | `test_sprint2_permissions.py:19-31` |
| Assert yếu kiểu `assert "chuỗi" in text` cho luồng chính | Không kiểm tra state, không kiểm tra element biến mất, bỏ sót regression | `week-05/test_login.py:52-54` |
| Log bằng `print` + đo `perf_counter` trong test | Không phải report; làm test khó đọc, dễ che lỗi | `week-05/test.py:12-16, 67-87` |
| Đặt tên file sai pattern pytest (`test.py`) | Test không chạy mà tưởng đã chạy | `13 collected` vs 16 hàm |

## 6. Phụ lục — output thô đã dùng làm bằng chứng

```
# repo A
$ python -m pytest --collect-only -q
week-04/test_smoke.py::test_smoke
week-05/test_login.py::test_login_success
week-05/test_login.py::test_login_invalid_password
week-05/test_login.py::test_login_invalid_username
week-06/test_input_keys.py::TestInputAndSpecialKeys::{arrow_up_increments_number, arrow_up_key_is_detected, enter_key_is_detected, number_input_and_clear, tab_key_is_detected}
week-07/test_download.py::{test_implicit_wait, test_explicit_wait_hidden_element, test_explicit_wait_rendered_element, test_timeout_exception}
13 tests collected in 0.36s

$ python -m pytest week-04 -v
week-04/test_smoke.py::test_smoke PASSED    [100%]
1 passed in 64.57s

$ python -m pytest week-05/test_login.py week-06 week-07 -v
12 passed in 134.48s

$ python -m pytest week-05 -q          # lần chạy lại
FAILED week-05/test_login.py::test_login_success - urllib3.exceptions.ReadTimeout
FAILED week-05/test_login.py::test_login_invalid_password - urllib3.exceptions.ReadTimeout
2 failed, 1 passed in 346.44s

$ python week-05/test.py
(exit 0, không in gì)

# repo B
$ python -m unittest -v test_business_rules test_sprint2_permissions test_sprint2_stock
Ran 17 tests in 0.674s
OK

$ python test_api.py          -> PASS: auth, RBAC, cart, address, wishlist, order, delivery, COD, RMA, review, chat, PO, coupon, content, ticket, cancel/restock
$ python test_sprint1_cod.py  -> PASS 1/3 / PASS 2/3 / PASS 3/3
$ python test_staff.py        -> PASS STAFF: login + restricted admin UI + server permissions + public registration is CUSTOMER
$ python test_v43.py          -> PASS V4.3: categories, suppliers, flash-sale pricing, cart/order snapshot, stocktake, review moderation, RBAC, PO, customer isolation
$ python test_v41.py          -> UnicodeDecodeError: 'charmap' codec can't decode byte 0x90 in position 413
$ $env:PYTHONUTF8=1; python test_v41.py -> PASS V4.1 (Silver 5858000 / Gold 11716000 / VIP 20503000)
```

## 26. Chọn lọc kỹ thuật cho nhóm 2 (so sánh trực tiếp)

### 26.1 Bảng phân tích

| Kỹ thuật của nhóm 1 | File tham khảo | Ưu điểm | Hạn chế | Phù hợp nhóm 2? | Phương án của nhóm 2 |
|---|---|---|---|---|---|
| Đặt tên test theo mã chức năng (`us-s1-01`) | `website-nike-online/test_sprint2_stock.py` | Truy vết test ↔ yêu cầu, dễ lập bảng test case | Mã không nói được test làm gì | **Nên học + cải tiến** | Giữ mã nhưng ghép mô tả: `test_car_03_increase_quantity_doubles_total` + docstring "CAR-03: ..." → vừa truy vết vừa đọc hiểu |
| Fixture tách hàm dùng chung | `kiem-thu/week-04/test_smoke.py:6`, `week-05/test.py:18`, `week-05/test_login.py:7`, `week-07/test_download.py:10` | Mỗi file tự chạy được | Khởi tạo/đóng driver copy-paste 3 lần, sửa 1 chỗ phải sửa 5 file | **Nên học + cải tiến** | Dùng fixture của `pytest-playwright` (`page`, `context`) + fixture trang trong `tuan-10/conftest.py`; không file nào tự `driver = webdriver.Chrome()` |
| Wait tường minh thay `sleep` | `kiem-thu/week-07/test_download.py:30-68` | Ổn định hơn sleep | Vẫn phải tự viết từng loại wait | **Nên học + cải tiến** | Playwright auto-wait + `expect`/`wait_for_function` theo điều kiện dữ liệu (xem `collection_page.sort_by`), không có `time.sleep` nào trong `tuan-10/` |
| CI tối thiểu chạy được trên Windows lẫn Linux | `website-nike-online/.github/workflows/ci.yml:17,32` (`compileall`, `PYTHONUTF8: "1"`) | Rẻ, chạy nhanh, bắt lỗi cú pháp | Không chạy test thật, không có artifact | **Nên học + cải tiến** | `web-tests.yml`: cài dependency + Chromium, **chạy pytest thật**, upload `reports/` (HTML + log + screenshot/trace), `concurrency` chống 2 job cùng đánh website |
| Biến môi trường hoá encoding trên Windows | `ci.yml:32` | Tránh `UnicodeDecodeError` khi in tiếng Việt | Chỉ áp ở CI, máy dev vẫn lỗi (`test_v41.py:81` fail khi thiếu `PYTHONUTF8=1`) | **Nên học + cải tiến** | `tuan-10/README.md` ghi rõ `chcp`/`PYTHONUTF8`; test không đọc file text nên không phụ thuộc encoding |
| Assert "không phát sinh side-effect" bằng snapshot trước/sau | `website-nike-online/test_sprint2_stock.py:64-73` (`before == snapshots(con)`) | Bắt được lỗi ghi dữ liệu khi input sai — assertion mạnh, ít người viết | Phải có DB nội bộ | **Nên học (tư duy)** | Với website thật không có DB, áp dụng tư duy tương đương: SEA-05 khẳng định trang không đổi hành vi (không dialog lạ, vẫn đúng domain), CAR-04 phải về đúng trạng thái rỗng + tổng 0 sau khi xoá |
| TDD đỏ → xanh → refactor qua commit | lịch sử commit repo B | Lịch sử giải thích được quyết định | Khó thấy nếu commit gộp | **Nên học** | Commit `tuan-10` chia theo hạng mục: khung → test → lỗi website → tài liệu → CI |
| Test UI thật trên trình duyệt | `kiem-thu/week-04/test_smoke.py:6,10` | Có bằng chứng automation trình duyệt thật | **Test site của người khác** (`the-internet.herokuapp.com`), không phải sản phẩm của nhóm; 3 test là dead code (`week-05/test.py` trùng `test_login.py`, không khớp pattern pytest) | **Nên học cách, KHÔNG học đối tượng** | Toàn bộ 46 test của nhóm 2 chạy trên chính website được giao (Mulgati), không test site demo |
| Gọi thẳng hàm Python của server thay vì qua UI | `website-nike-online/test_sprint2_stock.py:111` | Nhanh, ổn định, test được business rule | Không kiểm chứng được giao diện/JS; sản phẩm thật có **0 test UI** | **Không phù hợp** | Website thật không có mã nguồn → buộc phải test qua UI; dùng Page Object để giảm chi phí bảo trì |
| Monkey-patch biến global của server trong test | `test_sprint2_permissions.py:19-31` | Không cần DB thật | Test phụ thuộc cấu trúc bên trong, dễ vỡ | **Không phù hợp** | Không có mã nguồn để patch; nhóm 2 dùng HTTP check + DOM |
| Commit ảnh chụp vào Git | `anh/`, `week-*.png` trong repo A | Xem được trên GitHub | Phình repo, ảnh cũ sai lệch code hiện tại | **Không phù hợp** | Screenshot/trace do CI sinh ra và **upload artifact** (`reports/artifacts/`), `.gitignore` chặn `reports/` |
| Assert substring lỏng (`in body`) | `kiem-thu/week-05/test_login.py:52-54` | Dễ viết | PASS cả khi trang sai (chỉ cần chữ xuất hiện) | **Không phù hợp** | Assert theo đối tượng: `price() == 4_490_000`, `quantity() == "2"`, `total_amount() == unit*2` |
| `requirements.txt` không pin version | `kiem-thu/requirements.txt:1-3` | Cài nhanh | CI hôm nay xanh, mai đỏ vì upstream đổi | **Nên học + cải tiến** | `tuan-10/requirements.txt` pin `pytest==9.1.1`, `playwright==1.66.0`, `pytest-playwright==0.10.0`, `pytest-html==4.2.0` |
| POM / data-driven / xfail | không có trong cả 2 repo nhóm 1 | – | – | **Nhóm 2 tự bổ sung** | POM: `tuan-10/pages/`; data-driven: SEA-04 (3 từ khoá), SEA-05 (3 payload); xfail strict: 3 lỗi website |

### 26.2 Phân loại

- **Nên học và áp dụng:** tên test theo mã chức năng, wait tường minh, assert trạng thái trước/sau, CI chạy thật + artifact, TDD qua commit.
- **Nên học nhưng phải cải tiến:** fixture dùng chung (thay copy-paste bằng fixture), pin version, encoding Windows, CI không chỉ `compileall`.
- **Không phù hợp, không dùng:** test site của người khác, gọi thẳng hàm Python thay UI, monkey-patch global, commit screenshot, assert substring lỏng, 3 test dead code kiểu `week-05/test.py`.

### 26.3 So sánh nhóm 1 và nhóm 2

| Hạng mục | Nhóm 1 – repo `kiem-thu` | Nhóm 1 – repo `website-nike-online` | Nhóm 2 – `tuan-10` |
|---|---|---|---|
| Framework | pytest + 1 file unittest | unittest (stdlib) + script tuần tự | pytest + Playwright |
| Trình duyệt | Selenium 4 + Chrome thật | Không có | Playwright Chromium (desktop/mobile/tablet) |
| Đối tượng test | site demo bên thứ ba | sản phẩm tự viết (gọi hàm Python) | **website thật được giao (Mulgati)** |
| Số test chạy được | 13 (16 hàm, 3 dead code) | 17 unittest + 5 flow API | **49 (46 passed + 3 xfail)** |
| Page Object | Không | Không | Có (6 page object) |
| Data-driven | Không | Không | Có (SEA-04, SEA-05) |
| Fixture dùng chung | Không (copy-paste 3 lần) | Không | Có (`conftest.py`) |
| Screenshot khi fail | Không | Không | Có (`--screenshot=only-on-failure`) + trace |
| HTML report | Không (chỉ `pytest-html` khai báo) | Không | Có (`reports/report.html`) |
| GitHub Actions | Không có | Có (`ci.yml`, 4 run success) | Có (`web-tests.yml`, đã chạy thật: run success + PR success) |
| Pin version | Không | Không có requirements | Có |
| LICENSE | Không có | Không có | Không tái sử dụng code nhóm 1 |

### 26.4 Giấy phép

Cả `Trung927/kiem-thu` và `Trung927/website-nike-online` **không có file LICENSE** ⇒ theo mặc định là *all rights reserved*, không được phép sao chép mã nguồn. Vì vậy nhóm 2 **không copy bất kỳ đoạn code nào**; chỉ học phương pháp (đặt tên, cách wait, cách tổ chức CI, tư duy assert trạng thái) và tự viết lại bằng công nghệ khác (Playwright thay Selenium, Page Object + fixture mà nhóm 1 không có).
