# HW06 – Kiểm thử API hệ thống EShop

## 1. Tóm tắt kết quả kiểm thử

- **Số lượng API kiểm thử:** 3 API (mỗi API thuộc một nhóm Pool A, Pool B, Pool C).
- **Môi trường & Công cụ:** Backend EShop (`http://localhost:3000`, Node.js + Express + SQLite), Postman & Newman (tất cả request đính kèm header `X-Student-Id: 23120056`).

### Bảng tổng hợp số liệu

| API | Endpoint | AI sinh | Thêm (Extend) | Đã chạy (Executed) | Pass | Fail | Tỉ lệ Pass | Số Bug |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **API 1** (Pool A) | `PUT /api/users/me` | 80 *(74 sau audit + 6 chuẩn hóa)* | 7 | 87 | 44 | 43 | 50,6% | 8 |
| **API 2** (Pool B) | `PUT /api/orders/:id/cancel` | 50 *(56 trước audit)* | 5 | 55 | 43 | 12 | 78,2% | 6 |
| **API 3** (Pool C) | `POST /api/products` | 91 *(83 trước audit + 8 chuẩn hóa)* | 5 | 96 | 42 | 54 | 43,8% | 5 |
| **Tổng cộng** | **3 API** | **221** *(213 gốc)* | **17** | **238** | **129** | **109** | **54,2%** | **19** |

### Điểm nhấn chính từ báo cáo
- **Chất lượng kiểm thử & Lỗi phát hiện:** Tìm được tổng cộng **19 lỗi** (1 Critical, 8 High, 8 Medium, 2 Low), nổi bật là lỗi sập server khi `GET` sản phẩm `price = null` (`BUG-PC-02`), leo thang đặc quyền `role` (`BUG-UM-04`), lộ mật khẩu/thông tin nhạy cảm (`BUG-UM-08`), thiếu phân quyền tạo sản phẩm (`BUG-PC-01`) và lỗi race condition khi hủy đơn (`BUG-OC-06`).
- **Đánh giá hiệu suất AI (Gemini):** Trong 213 test case gốc do AI sinh, có **112 VALID (52,6%)**, **83 INCOMPLETE (39,0%)** và **18 INVALID (8,5%)**. AI bao phủ tốt phân vùng và biên nhưng cần con người rà soát lại các oracle mơ hồ, schema phản hồi và bổ sung các case mở rộng (Extend) về giao thức HTTP và race condition.

### Tài liệu đính kèm
- Báo cáo chính: `HW06_Report.md`
- Danh sách Test Case & Tổng hợp: `HW06_TC_API1.csv`, `HW06_TC_API2.csv`, `HW06_TC_API3.csv`, `HW06_Test_Summary.csv`
- Báo cáo lỗi: `BUG_LIST.md` và các file chi tiết `BUG-*.md`
- Đánh giá AI: `AI_Audit_Report_HW06.md`

---

## 2. Bảng tự chấm điểm (Self-Assessment)

| No. | Criteria | Grade | Self-Assessed Grade |
| :---: | :--- | :---: | :---: |
| 1 | API 1 — full pipeline (generate + audit + extend + execute + bugs) | 30 | 25 |
| 2 | API 2 — full pipeline (same criteria) | 30 | 25 |
| 3 | API 3 — full pipeline (same criteria) | 30 | 25 |
| 4 | Agent Skills (AI-driven test generator) | 10 | 0 |
| **Total** | | **100** | 75 |