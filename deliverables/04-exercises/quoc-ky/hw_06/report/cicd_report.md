# Báo Cáo Tích Hợp CI/CD Trên GitHub Actions (HW06 – Newman)

- **Sinh viên thực hiện:** Quốc Kỳ — `23120138`
- **Repository:** `https://github.com/faker26052005-lgtm/SUT-EShop`
- **Nhánh làm việc:** `QuocKy-HW06`
- **Workflow File:** [`.github/workflows/hw06-newman-ci.yml`](../../../../.github/workflows/hw06-newman-ci.yml)
- **Công cụ thực thi:** Newman + `newman-reporter-htmlextra` trên runner `ubuntu-latest` (Node.js 20)

---

## 1. Kiến Trúc & Sơ Đồ Pipeline CI/CD

Pipeline tự động khởi chạy máy chủ EShop SUT (`backend/server.js`) ngay trong môi trường GitHub Actions runner, chờ cổng `3000` sẵn sàng, sau đó thực thi tuần tự các bộ kiểm thử Postman/Newman cho cả 3 API đã chọn và lưu trữ báo cáo HTML dưới dạng Artifacts.

```mermaid
flowchart LR
    A["Trigger: push / PR / manual"] --> B["Checkout & Setup Node 20"]
    B --> C["backend: npm ci"]
    C --> D["Start server.js & wait-on :3000"]
    D --> E["Install newman + htmlextra"]
    E --> F["API 1: login_ddt (40 assertions)"]
    F --> G["API 2: advanced-workflow (6 assertions)"]
    G --> H["API 3: order_status_ddt (44 assertions)"]
    H --> I{"Run 2: Strict Defect Check?"}
    I -- "Run 1 (Không bật)" --> J["100% PASS (90/90)"]
    I -- "Run 2 (Bật CI-DEFECT-01)" --> K["1 FAIL (FR-09 Boundary Bug)"]
    J --> L["Upload HTML Artifacts (if: always)"]
    K --> L
```

---

## 2. Giải Thích Cấu Hình YAML (`hw06-newman-ci.yml`)

| Thành phần | Cấu hình áp dụng | Mục đích |
| :--- | :--- | :--- |
| **`on.push` / `pull_request`** | Theo dõi nhánh `QuocKy-HW06`, `main` với filter `paths` vào `hw_06/**` và file workflow; kèm `workflow_dispatch` | Tránh chạy thừa khi thành viên khác chỉnh sửa thư mục ngoài phạm vi HW06. |
| **Setup SUT Backend** | `working-directory: backend`, `npm ci`, `nohup node server.js > backend.log 2>&1 &`, `npx --yes wait-on http://localhost:3000/api/products -t 30000` | Tự động khởi tạo SQLite DB seed sạch mỗi lần CI chạy và đảm bảo API sẵn sàng trước khi Newman gửi request. |
| **Newman Execution** | Chạy CLI + xuất báo cáo `htmlextra` vào `newman-reports/ci/` cho 3 bộ suite (`data-driven-login`, `advanced-workflow`, `data-driven-order-status`) | Bao phủ toàn bộ 3 API (`POST /api/login`, `POST /api/apply-coupon`, `PUT /api/admin/orders/:id/status`), có inject `X-Student-Id: 23120138`. |
| **Strict Defect Step (Run 2)** | Chạy `postman/ci-strict-defect-check.postman_collection.json` | Kích hoạt đúng 1 assertion kiểm tra biên `SAVE10` (`order_amount = 300000`) theo SRS `FR-09` để minh họa pipeline bắt lỗi thật (`400` thay vì `200`). |
| **Upload Artifacts** | `actions/upload-artifact@v4` với `if: always()` | Đảm bảo báo cáo HTML của Newman và `backend/backend.log` luôn được lưu lại kể cả khi pipeline ở trạng thái FAIL (Run 2). |

---

## 3. Tổng Hợp 2 Kịch Bản Sample Runs

| Kịch bản | Commit SHA | GitHub Actions Run URL | Trạng thái | Assertions (Pass / Fail) | Mục đích minh họa |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Run 1 – All Passing** | [`d1e45c5`](https://github.com/faker26052005-lgtm/SUT-EShop/commit/d1e45c5) | [Run #47469961117](https://github.com/faker26052005-lgtm/SUT-EShop/actions/runs/47469961117) | **PASS (Green)** | **90 / 0** | Toàn bộ 3 API regression/data-driven suite đều pass 100% và xuất artifacts. |
| **Run 2 – 1 Failure** | [`ab8b710`](https://github.com/faker26052005-lgtm/SUT-EShop/commit/ab8b710) | [Run #47470526287](https://github.com/faker26052005-lgtm/SUT-EShop/actions/runs/47470526287) | **FAIL (Red)** | **90 / 1** | Kích hoạt đúng 1 test case fail (`CI-DEFECT-01`) bắt bug biên `>= min_order_amount` trên `POST /api/apply-coupon`. |

---

## 4. Chi Tiết & Minh Chứng Thực Tế

### 4.1. Sample Run 1 — All Tests Passing (`d1e45c5`)

- **Commit Message:** `ci: add GitHub Actions Newman pipeline (sample run 1 - all tests passing)`
- **Actions Run URL:** `https://github.com/faker26052005-lgtm/SUT-EShop/actions/runs/47469961117`
- **Kết quả:** Job `newman-api-tests` hoàn tất thành công với 0 lỗi:
  - API 1 (`data-driven-login.postman_collection.json` + `login_ddt.csv`): 8 iterations, 12 requests, **40/40 assertions passed**.
  - API 2 (`advanced-workflow.postman_collection.json`): 2 requests, **6/6 assertions passed**.
  - API 3 (`data-driven-order-status.postman_collection.json` + `order_status_ddt.csv`): 10 iterations, 32 requests, **44/44 assertions passed**.
- **Artifact:** `hw06-newman-ci-reports` được upload thành công.

![Run 1 Summary - All Tests Passing](./images/ci_run1_pass_summary.png)

![Run 1 Newman Logs - 0 Failed](./images/ci_run1_pass_logs.png)

---

### 4.2. Sample Run 2 — One Failing Test Case (`ab8b710`)

- **Commit Message:** `test(ci): enable strict defect assertion to demonstrate failing pipeline (sample run 2 - 1 failure)`
- **Actions Run URL:** `https://github.com/faker26052005-lgtm/SUT-EShop/actions/runs/47470526287`
- **Chi tiết test case FAIL (`CI-DEFECT-01`):**
  - Collection: [`postman/ci-strict-defect-check.postman_collection.json`](../postman/ci-strict-defect-check.postman_collection.json)
  - Kịch bản: Đăng nhập `test@eshop.com`, gọi `POST /api/apply-coupon` với `{"code": "SAVE10", "order_amount": 300000}` (đúng bằng ngưỡng tối thiểu `min_order_amount = 300000` theo `FR-09`).
  - Assertion: `[CI-DEFECT-01] SAVE10 at exact min_order_amount (300000) returns 200 OK per SRS FR-09`.
  - Lỗi thực tế trên CI: `AssertionError: expected response to have status code 200 but got 400` (`assertions: 1 executed, 1 failed`), làm job dừng với exit code `1` và vẫn upload artifact báo cáo HTML nhờ `if: always()`.

![Run 2 Summary - 1 Failure](./images/ci_run2_fail_summary.png)

![Run 2 Newman Logs - CI-DEFECT-01 Failure](./images/ci_run2_fail_logs.png)
