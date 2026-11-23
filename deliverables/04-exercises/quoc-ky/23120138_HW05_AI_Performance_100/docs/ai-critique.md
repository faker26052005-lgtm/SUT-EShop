# AI Critique (200–300 words) – HW05 Performance Testing

**Student:** Nguyen Quoc Ky | **Student ID:** 23120138 | **Class:** 23CLC02  
**Scope:** EShop REST API End-to-End Workflow

---

Cộng tác với AI trong bài tập HW05 giúp tăng tốc soạn thảo kịch bản JMeter nhưng bộc lộ nhiều điểm mù kỹ thuật nghiêm trọng. AI mắc các sai sót cốt lõi: bỏ qua think-time vi phạm Định luật Little; dùng chung tài khoản gây khóa dây chuyền 180s (HTTP 403); sai cú pháp IfController; và đọc sai lệch log .jtl khi nhầm giữa Average và P95, ngộ nhận Connect Time là độ trễ nội tại. Ngoài ra, AI còn ảo giác đề xuất Indexing và Connection Pooling cho cơ sở dữ liệu SQLite chỉ có 5 sản phẩm.

Nguyên nhân thất bại do bản chất mô hình ngôn ngữ lớn: suy luận theo xác suất văn bản phổ quát thay vì phân tích ràng buộc kiến trúc. AI không nhận thức được phân phối đuôi trễ (long-tail latency), cơ chế khóa ghi độc quyền (single-writer) của SQLite, hay hiện tượng rò rỉ bộ nhớ do biến mảng trong RAM Node.js.

Bài học cốt lõi: AI chỉ là trợ lý sơ thảo, kỹ sư kiểm thử phải nắm giữ chân lý kỹ thuật. Tuyệt đối không chấp nhận nhận định hiệu năng định tính nếu thiếu đối soát số liệu thô (Ground Truth). Kiểm thử hiệu năng đòi hỏi kết hợp toán học (Little's Law), phân tích hộp xám mã nguồn và tư duy phản biện thực nghiệm.
