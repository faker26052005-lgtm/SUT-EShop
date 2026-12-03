# State transition (FR-10 và tương tự)

## Quy trình
1. Từ spec, lập bảng: `Trạng thái hiện tại | Sự kiện/endpoint | Điều kiện | Trạng thái mới | Status/Message mong đợi`.
2. Luồng chính theo đề: pending → confirmed → shipping → delivered; thêm
   quy tắc hủy (cancel) CHÍNH XÁC như spec (hủy được ở trạng thái nào, ai
   được hủy, có hoàn tồn kho không).
3. Test chuyển hợp lệ: mỗi cạnh một test (precondition: tạo đơn và đưa tới
   trạng thái nguồn qua API).
4. Test chuyển không hợp lệ: nhảy bước (pending → shipping), đi ngược
   (shipping → confirmed), từ trạng thái cuối (delivered → bất kỳ), hủy ở
   trạng thái không được phép, giá trị trạng thái không tồn tại.
5. Test vai trò: user thường đổi trạng thái chỉ dành cho admin, admin đổi
   đơn không tồn tại.
6. Test tác động phụ: sau chuyển/hủy, GET lại đơn để xác nhận trạng thái; kiểm
   tồn kho/coupon nếu spec đề cập.
7. Mỗi precondition ghi rõ các request setup theo thứ tự.