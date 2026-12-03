# Schema validation

Với mỗi response chính (thành công, và lỗi chuẩn) tạo JSON Schema:
- `type`, `required`, `properties` (kiểu từng trường), `additionalProperties: false`
  nếu spec cho biết cấu trúc đóng.
- `enum` cho các trường trạng thái; `format`/`pattern` cho email, ngày, ID.
- Mảng: `items` + kiểm tra rỗng và nhiều phần tử.

Test gợi ý:
1. Response 2xx khớp schema đầy đủ.
2. Response lỗi 4xx có đúng khuôn (code/message).
3. Kiểu số/chuỗi/boolean đúng (ví dụ `price` là number, không phải string).
4. Không lộ trường nhạy cảm (password, hash, token của người khác).
5. `Content-Type: application/json`.
6. Trường null/optional hành xử đúng theo spec.
Dùng `tv4` trong Postman (`tv4.validate(json, schema)`).