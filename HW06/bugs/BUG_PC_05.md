# BUG-PC-05

**Tiêu đề Issue:** `[FR-12] Gửi request sai Content-Type / body không phải JSON tới POST /api/products gây lỗi 500 và lộ stack trace HTML`

| Trường | Giá trị | 
| ----- | ----- | 
| Bug ID | BUG-PC-05 | 
| Mức độ | Medium | 
| Feature | API 3 – POST /api/products (FR-12 – Quản lý sản phẩm) | 
| Yêu cầu SRS bị vi phạm | Xử lý lỗi chung & RFC 9110: Server phải từ chối sai định dạng media type / body lỗi cú pháp bằng mã `400 Bad Request` hoặc `415 Unsupported Media Type` ở định dạng JSON, không được trả về `500 Internal Server Error` hoặc làm lộ stack trace nội bộ. | 
| Môi trường | Windows, Postman Agent và Newman (collection `HW06_API3_run_all.postman_collection.json`), Backend localhost:3000 (khởi động lại server trước khi chạy), mọi request có header `X-Student-Id: 23120056` | 
| Nền tảng | Postman Agent, Newman | 
| Test liên quan | TC-PC-056 (`HW06_API3_run_all.postman_collection.json`) | 
| GitHub Issue | https://github.com/faker26052005-lgtm/SUT-EShop/issues/224 |
| Trạng thái | Open | 

## Các bước tái hiện

1. Đăng nhập tài khoản admin (`admin@eshop.com` / `Admin123!`) để lấy `token`.

2. Gửi `POST http://localhost:3000/api/products` kèm `Authorization: Bearer {token}`, `X-Student-Id: 23120056`, đặt header `Content-Type: text/plain` (hoặc gửi chuỗi raw text không phải JSON hợp lệ trong body).

3. Quan sát mã trạng thái và nội dung phản hồi từ server.

## Kết quả thực tế

Server trả về mã `500 Internal Server Error` với nội dung là trang HTML lỗi mặc định của Express chứa chi tiết `TypeError` (`AssertionError: thực tế 500 <!DOCTYPE html> ... <pre>TypeError: Canno: expected 500 to not deeply equal 500`).

## Kết quả mong đợi (theo SRS)

Server phải kiểm tra `Content-Type` và cấu trúc JSON đầu vào; nếu không hợp lệ phải trả về mã `400 Bad Request` hoặc `415 Unsupported Media Type` với body JSON chứa thông báo lỗi (`message`/`error`), không trả về `500` và không rò rỉ stack trace.

## Nguyên nhân nghi ngờ

Khi request không có `Content-Type: application/json`, middleware `express.json()` bỏ qua không parse body khiến `req.body` mang giá trị `undefined`. Handler phía sau truy cập trực tiếp thuộc tính trên `req.body` (ví dụ `req.body.name`) mà không kiểm tra `req.body` tồn tại, gây ra ngoại lệ `TypeError` chưa được bắt lỗi.

## Bằng chứng

Cần chụp (đặt trong `bugs/screenshots/`):

* `BUG-PC-05-500-html-stacktrace.png`: request `POST /api/products` với `Content-Type: text/plain` nhận về response `500` dạng HTML lộ `TypeError`.

* `BUG-PC-05-newman-failed.png`: báo cáo Newman case `TC-PC-056` fail.