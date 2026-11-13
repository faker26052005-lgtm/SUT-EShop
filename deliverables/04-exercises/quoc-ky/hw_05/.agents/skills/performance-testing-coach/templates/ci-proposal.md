# Đề xuất Mô hình Continuous Performance Testing (Task 3 – G9.6 Disrupt)

Tài liệu này cung cấp mô hình kiến trúc tích hợp kiểm thử hiệu năng liên tục vào quy trình CI/CD (Continuous Integration / Continuous Delivery), giúp phát hiện sớm sự suy thoái hiệu năng (Performance Regression) ngay từ cấp độ Pull Request.

---

## 1. Sơ đồ Luồng Tích hợp CI/CD (Mermaid Flowchart)

```mermaid
flowchart TD
    A["Developer tạo Pull Request / Push Commit vào repo SUT"] --> B{"Phân tích phạm vi thay đổi<br/>(Git Path Filtering)?"}
    
    B -- "Chỉ đổi Docs / Markdown / Static Assets" --> Z["Bỏ qua Perf Test<br/>Ghi nhận trạng thái Green"]
    B -- "Chạm vào backend/, DB schema, dependencies, configs" --> C["Khởi tạo môi trường Test chuẩn hóa<br/>(Docker / Isolated Runner)"]
    
    C --> D["Chạy Smoke Performance Test<br/>(Workflow E2E rút gọn, 10 VUs trong 2 phút)"]
    D --> E["Trích xuất số liệu P95 & Error Rate qua jtl_stats.py"]
    
    E --> F{"P95 tăng > 15% so với Baseline<br/>hoặc Error Rate > 1%?"}
    
    F -- "Không (Hiệu năng đạt SLA)" --> G["Pass CI Check<br/>Cập nhật Rolling Baseline định kỳ"]
    F -- "Có (Nghi ngờ có suy thoái)" --> H["Thực thi xác thực lặp lại (Retry N=2 lần)<br/>loại trừ nhiễu phần cứng"]
    
    H --> I{"Sau 2 lần chạy lại<br/>vẫn vượt ngưỡng cảnh báo?"}
    
    I -- "Không (Nhiễu tạm thời)" --> G
    I -- "Có (Xác nhận Regression thật)" --> J["FAIL CI CHECK & CẢNH BÁO:<br/>1. Block merge Pull Request<br/>2. Comment chi tiết P95 diff lên PR<br/>3. Tạo Issue gắn nhãn 'performance-regression'"]
    
    J --> K["Kích hoạt kịch bản Full Load / Stress Test<br/>trên Staging Server theo lịch Nightly Build"]
```

---

## 2. Phân tích Đánh Đổi Đa Chiều (Multidimensional Trade-offs)

Việc áp dụng kiểm thử hiệu năng vào CI/CD mang lại lợi ích lớn nhưng đòi hỏi phải giải quyết các bài toán đánh đổi kỹ thuật thực tế:

| Khía cạnh đánh đổi | Phương án lựa chọn | Ưu điểm (Pros) | Thách thức & Nhược điểm (Cons) | Giải pháp tối ưu đề xuất |
| :--- | :--- | :--- | :--- | :--- |
| **1. Chi phí hạ tầng (Infrastructure Cost)** | Dedicated CI Runner cố định vs Shared Virtual Runner (GitHub Actions). | Dedicated runner cho kết quả đo đạc ổn định, không bị ảnh hưởng bởi tiến trình hàng xóm (Noisy Neighbor). | Chi phí duy trì server riêng tốn kém; server nhàn rỗi khi không có PR. | Sử dụng **Hybrid Runner**: Dùng ephemeral runner cho Smoke Test ngắn ở mỗi PR; chỉ bật Dedicated Bare-metal server cho Nightly Full Run. |
| **2. Thời gian chạy Pipeline (Build Latency)** | Chạy Full Test (15–30p) vs Chạy Smoke Perf Test (2–3p). | Chạy full giúp kiểm tra toàn diện cả điểm gãy và rò rỉ bộ nhớ. | Tắc nghẽn tiến độ phát triển, developer phải chờ đợi lâu để merge code. | **Phân tầng kiểm thử (Tiered Testing):** Mỗi PR chỉ chạy **Smoke Perf Test (2 phút)**; các bài test nặng (Load/Stress/Endurance) chuyển sang chạy **Nightly Build**. |
| **3. Báo động giả (False Alarms Mitigation)** | Ngưỡng tĩnh tuyệt đối (Hard Threshold) vs Ngưỡng động trượt (Rolling Baseline). | Hard threshold (ví dụ: P95 < 500ms) dễ cấu hình, rõ ràng. | Dễ báo động giả khi runner bị nghẽn mạng hoặc CPU tạm thời, làm mất uy tín của pipeline (Alert Fatigue). | **Áp dụng Rolling Baseline:** So sánh P95 của PR với trung bình của 10 commit gần nhất, kèm cơ chế **Auto-retry 2 lần** trước khi đánh fail. |
| **4. Phạm vi kích hoạt (Path Filtering)** | Kích hoạt mọi commit vs Lọc theo đường dẫn thay đổi file. | Không bỏ sót bất kỳ thay đổi nào. | Lãng phí tài nguyên cho các commit chỉ sửa tài liệu, UI hay file README. | Thiết lập **Git Diff Filter**: Chỉ trigger kiểm thử khi có thay đổi trong `backend/**`, `package.json`, hoặc `prisma/**`. |
