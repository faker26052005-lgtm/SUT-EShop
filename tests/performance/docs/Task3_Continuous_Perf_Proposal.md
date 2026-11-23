# Task 3 — Đề xuất mô hình Continuous Performance Testing (G9.6 Disrupt)

## 1. Mục tiêu
Xây dựng một quy trình **Continuous Performance Testing (CPT)** tự động gắn vào GitHub Actions cho hệ thống `eshop-sut`, giúp:
1. Theo dõi các commit/Pull Request mới của SUT.
2. Quyết định thông minh **có chạy kiểm thử hiệu năng hay không** để tối ưu chi phí.
3. Tự động đo và **gắn cờ hồi quy `p95` (`p95 regression`)** trước khi code được merge vào nhánh `main`.

---

## 2. Cơ chế hoạt động của mô hình

### 2.1. Theo dõi Commit & Bộ lọc quyết định chạy test (Smart Trigger)
Không phải mọi commit đều ảnh hưởng đến hiệu năng API. Pipeline sử dụng **Path Filter** trên sự kiện `push` / `pull_request` vào `main`:
* **Kích hoạt chạy Performance Test** khi commit có thay đổi tại:
  * `backend/**` (`server.js`, `database.js`, `package.json`, truy vấn SQL, middleware).
  * `tests/performance/plans/**` hoặc `tests/performance/data/**` (thay đổi kịch bản/dữ liệu test).
* **Bỏ qua (Skip)** khi commit chỉ sửa tài liệu (`*.md`, `docs/**`), slide/báo cáo (`deliverables/**`), hoặc CSS/text tĩnh ở frontend.

### 2.2. Phân tầng thực thi (Tiered Execution)
* **Tầng 1 — PR Gate (Nhanh, ~90 giây)**: Chạy khi mở/cập nhật Pull Request. Khởi động `node server.js` trên DB sạch, chạy **warm-up 10s**, sau đó chạy kịch bản **Load rút gọn (`80` users, `60s`)** bằng JMeter CLI để lấy file `.jtl`.
* **Tầng 2 — Nightly / Pre-Release Gate (Sâu, ~12 phút)**: Chạy tự động lúc 02:00 sáng hoặc trước khi gắn tag release. Chạy đầy đủ **Stepped Stress (`100→200→400→600` users)** và **Endurance (`320` users, `10 phút`)** để kiểm tra memory leak và cập nhật lại bảng Baseline.

### 2.3. Quy tắc gắn cờ hồi quy `p95` (`p95 Regression Gate`)
Sử dụng số liệu thực nghiệm vừa đo được trên `eshop-sut` làm mốc **Baseline** (từ Load `80` users: các API đơn lẻ có `p95 = 14–27 ms`, `E2E Admin Workflow p95 = 105.1 ms`, `Error % = 0%`; ngưỡng Endurance `320` users: `p95 = 1,016 ms`).

Sau mỗi lần chạy JMeter, script phân tích `.jtl` so sánh `p95_PR` với `p95_baseline` và gắn cờ **REGRESSION DETECTED** (fail check + comment bảng so sánh lên PR) nếu thỏa **một trong các điều kiện**:
1. **Hồi quy tương đối + tuyệt đối**: `(p95_PR > p95_baseline × 1.20) AND (p95_PR - p95_baseline > 50 ms)` *(chỉ tính là hồi quy khi vừa tăng trên 20% vừa lệch tối thiểu 50 ms)*.
2. **Vi phạm SLA cứng**: `p95_PR > 2,000 ms` (cho từng API) hoặc `p95_PR > 5,000 ms` (cho `E2E Admin Workflow`).
3. **Tăng tỷ lệ lỗi**: `Error % > 1.0%`.

> **Cơ chế chống nhiễu tức thời**: Nếu lần chạy đầu bị gắn cờ hồi quy, CI tự động **re-run 1 lần** trước khi chốt Fail PR.

---

## 3. Sơ đồ luồng (Flow Chart)

```mermaid
flowchart TD
    A["Developer Push / Open PR"] --> B{"Path Filter:<br/>Sửa backend/** hoặc<br/>tests/performance/**?"}
    B -- "Không (chỉ sửa docs/UI)" --> C["Skip Perf Test<br/>(Pass ngay, tiết kiệm CI)"]
    B -- "Có" --> D["Start Clean SUT<br/>(Reset SQLite + Warm-up 10s)"]
    D --> E["Run JMeter CLI<br/>(Load 80 users / 60s -> .jtl)"]
    E --> F["Python Parser:<br/>Tính p95 & Error % từng API"]
    F --> G{"p95 > Baseline * 1.20<br/>AND chênh > 50ms<br/>hoặc vượt SLA / Error > 1%?"}
    G -- "Không" --> H["PASS: Comment bảng p95<br/>lên PR & cho phép Merge"]
    G -- "Có (Lần 1)" --> I{"Đã Re-run<br/>xác nhận chưa?"}
    I -- "Chưa" --> D
    I -- "Rồi (Vẫn vi phạm)" --> J["FLAG REGRESSION:<br/>Fail CI Check & Cảnh báo Dev"]
```

---

## 4. Phân tích Trade-offs (Đánh đổi)

| Khía cạnh | Vấn đề thực tế | Giải pháp cân bằng trong mô hình |
| :--- | :--- | :--- |
| **Chi phí (Cost)** | • Chạy full Stress + Endurance (`10–15 phút`) trên mỗi commit sẽ làm dev phải chờ lâu và tốn phút CI.<br>• Chạy JMeter + Node.js chung trên 1 máy (như đã quan sát `Java SE binary` cạnh tranh CPU/Disk I/O với `node.exe` trên localhost) gây sai số. | • **Path Filter** loại bỏ các commit không liên quan.<br>• **Phân tầng**: PR chỉ chạy Load ngắn (`60s`), bài nặng dời sang **Nightly**.<br>• Dùng **self-hosted / dedicated runner** cho Nightly để tách tải hoặc giữ cấu hình phần cứng cố định. |
| **Cảnh báo giả (False Alarms)** | • Trên cloud shared runner, các tiến trình khác (*noisy neighbors*) chiếm CPU/Disk I/O làm `p95` nhảy vọt giả.<br>• Với các API rất nhanh (`p50 = 4 ms`, `p95 = 34 ms`), chỉ cần dao động `10 ms` đã thành `+29%` (gây báo động giả nếu chỉ dùng ngưỡng `%`). | • **Ngưỡng kép (`+20%` AND `> 50 ms`)**: Loại bỏ nhiễu ở các API có độ trễ gốc quá nhỏ.<br>• **Warm-up `10s`** trước khi đo để ổn định JIT/SQLite cache.<br>• **Auto Re-run 1 lần** khi bị flag để lọc nhiễu nhất thời. |
