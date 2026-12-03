# Gợi ý hướng để người dùng tự tìm test AI bỏ sót
(Chỉ là hướng nghĩ. Người dùng tự viết test và tự giải thích.)

- Race condition: hai request đổi trạng thái/đặt hàng cùng lúc.
- Idempotency: gửi lặp cùng yêu cầu tạo đơn/thanh toán.
- Test chuỗi nhiều bước phụ thuộc trạng thái mà prompt không nêu.
- IDOR giữa hai tài khoản thật (cần hai token).
- Role escalation qua body/query/header.
- Mass assignment trên trường server tính (giá, tổng tiền, trạng thái).
- Giá trị số cực đoan (âm, tràn, thập phân) và làm tròn tiền VND.
- Lockout theo thời gian (mở khóa sau bao lâu) và reset bộ đếm.
- Tác động phụ: tồn kho, coupon đã dùng, lịch sử đơn.
- Hành vi khác nhau giữa spec và SUT thực tế (nguồn bug thật).
Khi giải thích "vì sao AI bỏ sót": chọn lý do thật sự áp dụng — chất lượng
prompt, giới hạn mô hình, hay đặc điểm của API.