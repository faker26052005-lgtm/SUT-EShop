# Cơ chế Khóa Tài khoản (Account Lockout) của SUT EShop & Quy trình Reset

Tài liệu này phân tích chi tiết cơ chế khóa tài khoản được cài đặt trong mã nguồn thực tế của hệ thống SUT EShop và hướng dẫn quy trình phòng tránh, xử lý mở khóa giữa các lần chạy kiểm thử hiệu năng.

---

## 1. Cơ chế Lockout trong Mã nguồn Thực tế (`backend/server.js`)

Cơ chế xử lý đăng nhập và khóa tài khoản nằm tại dòng 32–66 của file `backend/server.js`:

```javascript
app.post("/api/login", (req, res) => {
  const { email, password } = req.body;

  db.get("SELECT * FROM users WHERE email = ?", [email], (err, user) => {
    if (err) return res.status(500).json({ error: err.message });
    if (!user)
      return res.status(401).json({ error: "Invalid email or password" });

    // Kiểm tra trạng thái khóa
    if (user.locked_until && new Date() < new Date(user.locked_until)) {
      return res
        .status(403)
        .json({ error: "Tài khoản đã bị khóa. Vui lòng thử lại sau." });
    }

    if (user.password === password) {
      // Đăng nhập thành công: reset bộ đếm và xóa thời gian khóa
      db.run(
        "UPDATE users SET login_attempts = 0, locked_until = NULL WHERE id = ?",
        [user.id],
      );
      const token = jwt.sign({ id: user.id, role: user.role }, SECRET_KEY);
      res.json({ message: "Login successful", token, user });
    } else {
      // Đăng nhập thất bại: CỘNG 2 VÀO BỘ ĐẾM (Bug nghiệp vụ của SUT)
      const newAttempts = user.login_attempts + 2;
      let lockedUntil = null;
      if (newAttempts >= 3) {
        // Khóa trong 180,000 ms (180 giây = 3 phút)
        lockedUntil = new Date(Date.now() + 180000).toISOString();
      }
      db.run(
        "UPDATE users SET login_attempts = ?, locked_until = ? WHERE id = ?",
        [newAttempts, lockedUntil, user.id],
      );
      res.status(401).json({ error: "Invalid email or password" });
    }
  });
});
```

### 🔍 Điểm Kỹ thuật Cần Đặc biệt Lưu ý:
1. **Lỗi logic cộng 2 (`newAttempts = user.login_attempts + 2`):**
   * Lần sai thứ 1: `login_attempts = 0 + 2 = 2` ($< 3$, chưa khóa, trả về `401`).
   * Lần sai thứ 2: `login_attempts = 2 + 2 = 4` ($\ge 3$, **bị khóa ngay lập tức trong 180 giây**).
   * $\rightarrow$ SUT thực tế bị khóa chỉ sau **2 lần nhập sai mật khẩu** (thay vì 3 lần như đặc tả SRS).
2. **Mã phản hồi HTTP khi bị khóa:**
   * Server trả về mã **HTTP `403 Forbidden`** (kèm JSON `{"error": "Tài khoản đã bị khóa..."}`).
3. **Chi phí ghi cơ sở dữ liệu ở mỗi lần đăng nhập:**
   * Dù đăng nhập thành công hay thất bại, server đều chạy câu lệnh `UPDATE users SET...` vào SQLite. Dưới tải lớn (Stress Test), thao tác ghi này trên SQLite sẽ gây ra hiện tượng nghẽn khóa ghi (`SQLITE_BUSY`).

---

## 2. Giải pháp Phòng tránh Lockout trong Kịch bản E2E Workflow

Để kịch bản kiểm thử tải thông thường (Load Test) không bị lỗi khóa tài khoản giả tạo:
1. **Mỗi Virtual User một tài khoản riêng biệt:**
   * Không cho nhiều thread dùng chung một tài khoản đăng nhập.
   * File `data/users.csv` phải có ít nhất 200 tài khoản được tạo trước trong SQLite thông qua lệnh `python scripts/manage_sut_db.py seed --users 200`.
2. **Cấu hình CSV Data Set Config chuẩn:**
   * `Recycle on EOF`: **False**
   * `Stop thread on EOF`: **True**
   * `Sharing mode`: **All threads**
   * Nhờ đó, mỗi Virtual User đọc một dòng duy nhất và dùng mật khẩu chuẩn (`Test1234!`), đảm bảo không có lỗi 401/403.

---

## 3. Quy trình Mở khóa & Reset Database Giữa các Lần Chạy (Reset Procedure)

Khi chạy Stress Test hoặc Spike Test, nếu xuất hiện lỗi 403 do tài khoản bị khóa hoặc cơ sở dữ liệu SQLite bị nghẽn:

### Các bước thực hiện bắt buộc:
1. **Bước 1 – Dừng kịch bản:** Đợi JMeter kết thúc hoàn toàn và ghi xong file `.jtl`.
2. **Bước 2 – Mở khóa toàn bộ tài khoản:**
   Chạy lệnh tiện ích trực tiếp vào SQLite:
   ```bash
   python scripts/manage_sut_db.py unlock
   ```
   *Lệnh này sẽ thực thi:* `UPDATE users SET login_attempts = 0, locked_until = NULL;` và in ra thông báo thời gian mở khóa.
3. **Bước 3 – Xác nhận trạng thái mở khóa:**
   ```bash
   python scripts/manage_sut_db.py status
   ```
   *Đảm bảo số lượng tài khoản bị khóa (`locked_users`) trở về `0`.*
4. **Bước 4 – Ghi nhận vào báo cáo:**
   * Ghi rõ trong mục kết quả: Thời điểm mở khóa, lý do kích hoạt lockout (do Stress Test gây quá tải hay sai mật khẩu), và số lượng tài khoản được phục hồi.
