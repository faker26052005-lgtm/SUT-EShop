# Hướng dẫn Cộng tác & Tổng hợp Báo cáo Nghiên cứu Paper

Thư mục này chứa báo cáo nghiên cứu và thực nghiệm về **API & Contract Testing** (AutoRestTest & Schemathesis) trên hệ thống `SUT-EShop`. Để các thành viên dễ dàng làm việc song song qua Git mà không bị xung đột (merge conflicts), nội dung báo cáo được tách thành từng phần độc lập trong thư mục `sections/`.

---

## 1. Cấu trúc thư mục

```text
deliverables/02-reports/paper/
├── paper-report-template.md        # Đề cương gốc để đối chiếu cấu trúc
├── paper-final-report.md           # Báo cáo hoàn chỉnh (tự động sinh bởi build-report.sh)
├── build-report.sh                 # Script gộp các phần trong sections/ thành paper-final-report.md
├── README.md                       # Tài liệu hướng dẫn này
├── assets/                         # Thư mục lưu hình ảnh, sơ đồ, ảnh chụp log thực nghiệm
│   ├── 01-overview/
│   ├── 02-autoresttest/
│   └── 03-schemathesis/
└── sections/                       # Các phần nội dung tách rời để phân công viết
    ├── 00-header.md                # Tiêu đề báo cáo & Thông tin chung
    ├── 01-overview.md              # Phần 1: Tổng quan & Quyết định lựa chọn Paper
    ├── 02-autoresttest.md          # Phần 2: Nghiên cứu & Thực nghiệm Paper 1 (AutoRestTest)
    ├── 03-schemathesis.md          # Phần 3: Nghiên cứu & Thực nghiệm Paper 2 (Schemathesis)
    ├── 04-comparison-conclusion.md # Phần 4: Tổng hợp, So sánh & Kết luận
    └── 05-references.md            # Phần 5: Tài liệu tham khảo (References)
```

---

## 2. Quy ước khi viết từng phần (`sections/*.md`)

1. **Chỉ chỉnh sửa file thuộc phần được phân công** trong thư mục `sections/`. Không sửa trực tiếp trên file `paper-final-report.md` vì file này sẽ bị ghi đè khi chạy script gộp.
2. **Cấp độ Heading (Tiêu đề):**
   - File `00-header.md` chứa tiêu đề chính `# BÁO CÁO...` và `## Thông tin chung...`
   - Các file từ `01-*.md` đến `05-*.md` bắt đầu từ Heading cấp 2 (`## 1. ...`, `## 2. ...`), các mục con dùng `###`, `####`.
   - **Không cần** thêm dấu gạch ngang phân cách `---` ở đầu hoặc cuối mỗi file con (script `build-report.sh` sẽ tự động chèn `---` ngăn cách giữa các phần lớn).
3. **Quản lý hình ảnh & sơ đồ (`assets/`):**
   - Lưu ảnh minh họa vào đúng thư mục con tương ứng trong `assets/` (ví dụ: `assets/02-autoresttest/spdg-graph.png`).
   - Khi chèn ảnh trong file `sections/*.md`, bạn có thể viết:
     - `![Mô tả ảnh](../assets/02-autoresttest/spdg-graph.png)` (để xem trước trực tiếp khi mở file trong `sections/`), **hoặc**
     - `![Mô tả ảnh](assets/02-autoresttest/spdg-graph.png)`.
   - Khi chạy `build-report.sh`, đường dẫn `../assets/...` sẽ tự động được chuẩn hóa thành `assets/...` trong `paper-final-report.md`.

---

## 3. Cách gộp báo cáo hoàn chỉnh

Sau khi cập nhật nội dung trong `sections/`, chạy lệnh sau từ thư mục gốc dự án hoặc trực tiếp trong thư mục `paper/`:

```bash
./deliverables/02-reports/paper/build-report.sh
```

Hoặc nếu đang đứng tại thư mục `deliverables/02-reports/paper/`:

```bash
./build-report.sh
```

Script sẽ tự động đọc tất cả các file `sections/*.md` theo thứ tự số `00` → `05`, chuẩn hóa đường dẫn ảnh, chèn dòng phân cách `---` và xuất ra file `paper-final-report.md`.
