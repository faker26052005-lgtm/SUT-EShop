#!/usr/bin/env bash
# ==============================================================================
# Script: setup_preconditions.sh
# Mục đích: Tự động hóa toàn bộ Tiền điều kiện (Preconditions) cho HW05
# Quy trình: Kiểm tra Backend -> Clear đơn hàng cũ/lockout -> Nạp 200 user & xuất CSV -> Kiểm tra sẵn sàng
# Tác giả: Nguyễn Quốc Kỳ (MSSV: 23120138 - Lớp: 23CLC02)
# ==============================================================================

set -e

# Thiết lập màu sắc ANSI cho terminal
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
CYAN='\033[0;36m'
BOLD='\033[1m'
NC='\033[0m' # No Color

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HW05_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
BACKEND_DIR="$(cd "$HW05_DIR/../../../../backend" 2>/dev/null && pwd || echo "")"
DB_PATH=""

if [ -n "$BACKEND_DIR" ] && [ -f "$BACKEND_DIR/database.sqlite" ]; then
    DB_PATH="$BACKEND_DIR/database.sqlite"
elif [ -f "$HW05_DIR/../../../../backend/database.sqlite" ]; then
    DB_PATH="$(cd "$HW05_DIR/../../../../backend" && pwd)/database.sqlite"
fi

echo -e "${CYAN}${BOLD}"
echo "=================================================================="
echo "    THIẾT LẬP TIỀN ĐIỀU KIỆN TỰ ĐỘNG - SUT ESHOP PERFORMANCE      "
echo "    Sinh viên: Nguyễn Quốc Kỳ (23120138 - 23CLC02)               "
echo "=================================================================="
echo -e "${NC}"

# ------------------------------------------------------------------------------
# BƯỚC 1: KIỂM TRA SỰ SẴN SÀNG CỦA SUT BACKEND
# ------------------------------------------------------------------------------
echo -e "${BLUE}[BƯỚC 1/4] Kiểm tra dịch vụ SUT Backend API (http://localhost:3000)...${NC}"
HTTP_STATUS=$(curl -s -o /dev/null -w "%{http_code}" --max-time 2 http://localhost:3000/api/products 2>/dev/null || true)
if [ -z "$HTTP_STATUS" ]; then
    HTTP_STATUS="000"
fi

if [ "$HTTP_STATUS" = "200" ]; then
    echo -e "  ${GREEN}✓ SUT Backend đang chạy tại http://localhost:3000 (HTTP 200 OK)${NC}"
else
    echo -e "  ${YELLOW}⚠ CẢNH BÁO: Không kết nối được Backend SUT tại port 3000 (HTTP: $HTTP_STATUS)${NC}"
    echo -e "  ${YELLOW}  Để chạy kịch bản kiểm thử, hãy mở 1 terminal riêng và khởi động SUT:${NC}"
    if [ -n "$BACKEND_DIR" ]; then
        echo -e "  ${BOLD}  cd \"$BACKEND_DIR\" && node server.js${NC}"
    else
        echo -e "  ${BOLD}  cd backend && node server.js${NC}"
    fi
    echo -e "  ${YELLOW}  (Tiếp tục thiết lập CSDL và CSV bên dưới...)${NC}"
fi

# ------------------------------------------------------------------------------
# BƯỚC 2: DỌN DẸP TRẠNG THÁI CSDL (CLEAR OLD ORDERS & UNLOCK ACCOUNTS)
# ------------------------------------------------------------------------------
echo -e "\n${BLUE}[BƯỚC 2/4] Dọn dẹp đơn hàng cũ và mở khóa toàn bộ tài khoản (Clean State)...${NC}"
python3 - <<EOF
import sqlite3, sys
from pathlib import Path

db_candidates = [
    Path("$DB_PATH") if "$DB_PATH" else None,
    Path("$HW05_DIR/../../../../backend/database.sqlite"),
    Path("/home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/database.sqlite")
]
db_file = None
for p in db_candidates:
    if p and p.exists():
        db_file = p.resolve()
        break

if not db_file:
    print("  [!] Không tìm thấy file database.sqlite để dọn dẹp!")
    sys.exit(0)

try:
    conn = sqlite3.connect(db_file)
    c = conn.cursor()
    # Xóa đơn hàng và lịch sử coupon của các bài test trước
    c.execute("DELETE FROM orders")
    deleted_orders = c.rowcount
    c.execute("DELETE FROM coupon_usage")
    deleted_coupons = c.rowcount
    # Mở khóa toàn bộ user
    c.execute("UPDATE users SET login_attempts = 0, locked_until = NULL")
    unlocked_users = c.rowcount
    conn.commit()
    conn.close()
    print(f"  ✓ Đã dọn sạch: {deleted_orders} đơn hàng cũ, {deleted_coupons} lượt coupon cũ.")
    print(f"  ✓ Đã reset bộ đếm login_attempts = 0 và mở khóa cho {unlocked_users} tài khoản.")
except Exception as e:
    print(f"  [!] Lỗi khi dọn dẹp CSDL: {e}")
EOF

# ------------------------------------------------------------------------------
# BƯỚC 3: NẠP DỮ LIỆU KIỂM THỬ (SEED 200 USERS & XUẤT ĐỒNG BỘ 3 FILE CSV)
# ------------------------------------------------------------------------------
echo -e "\n${BLUE}[BƯỚC 3/4] Nạp 200 users kiểm thử và đồng bộ các file dữ liệu CSV...${NC}"
python3 "$HW05_DIR/.agents/skills/performance-testing-coach/scripts/manage_sut_db.py" seed --users 200 --out-dir "$HW05_DIR/data"

# ------------------------------------------------------------------------------
# BƯỚC 4: KIỂM TRA TÍNH TOÀN VẸN VÀ XÁC THỰC SẴN SÀNG
# ------------------------------------------------------------------------------
echo -e "\n${BLUE}[BƯỚC 4/4] Kiểm tra tính toàn vẹn của dữ liệu và trạng thái CSDL...${NC}"

# Kiểm tra dòng file CSV
echo -e "  ${CYAN}Kiểm tra số lượng dòng các file CSV dữ liệu:${NC}"
wc -l "$HW05_DIR/data/users.csv" "$HW05_DIR/data/products.csv" "$HW05_DIR/data/checkout.csv" | sed 's/^/    /'

# Hiển thị bảng trạng thái DB
python3 "$HW05_DIR/.agents/skills/performance-testing-coach/scripts/manage_sut_db.py" status

echo -e "\n${GREEN}${BOLD}=================================================================="
echo " [READY] TOÀN BỘ TIỀN ĐIỀU KIỆN ĐÃ ĐƯỢC THIẾT LẬP HOÀN TẤT!"
echo " Hệ thống đã sẵn sàng cho Video Demo & Performance Testing."
echo -e "==================================================================${NC}"
