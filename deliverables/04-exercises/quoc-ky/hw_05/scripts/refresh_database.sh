#!/usr/bin/env bash
# ==============================================================================
# Script: refresh_database.sh
# Mục đích: Làm mới / Khôi phục cơ sở dữ liệu SQLite sau khi thực hiện kiểm thử
# Chế độ:
#   1. Mặc định / --soft: Dọn sạch đơn hàng tạm, mở khóa tài khoản, giữ nguyên 200 user
#   2. --hard / --full  : Khôi phục CSDL về trạng thái xuất xưởng nguyên bản (node database.js)
# Tác giả: Nguyễn Quốc Kỳ (MSSV: 23120138 - Lớp: 23CLC02)
# ==============================================================================

set -e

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

MODE="soft"
if [ "$1" = "--hard" ] || [ "$1" = "--full" ] || [ "$1" = "-h" ]; then
    MODE="hard"
fi

echo -e "${CYAN}${BOLD}"
echo "=================================================================="
echo "    LÀM MỚI CƠ SỞ DỮ LIỆU SUT ESHOP (POST-TEST DATABASE REFRESH)  "
echo "    Chế độ: $(echo "$MODE" | tr '[:lower:]' '[:upper:]')         "
echo "=================================================================="
echo -e "${NC}"

if [ "$MODE" = "hard" ]; then
    echo -e "${YELLOW}[HARD RESET] Khôi phục toàn bộ CSDL về trạng thái xuất xưởng ban đầu...${NC}"
    if [ -n "$BACKEND_DIR" ] && [ -f "$BACKEND_DIR/database.js" ]; then
        (cd "$BACKEND_DIR" && node database.js)
        echo -e "  ${GREEN}✓ Đã thực thi node database.js thành công.${NC}"
    else
        echo -e "  ${RED}✗ Không tìm thấy thư mục backend hoặc file database.js!${NC}"
        exit 1
    fi
else
    echo -e "${BLUE}[SOFT REFRESH] Mở khóa tài khoản & Dọn dẹp đơn hàng tạm (Giữ 200 users)...${NC}"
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
    print("  [!] Không tìm thấy file database.sqlite!")
    sys.exit(0)

try:
    conn = sqlite3.connect(db_file)
    c = conn.cursor()
    # 1. Xóa toàn bộ đơn hàng phát sinh trong bài kiểm thử tải
    c.execute("DELETE FROM orders")
    deleted_orders = c.rowcount
    c.execute("DELETE FROM coupon_usage")
    deleted_coupons = c.rowcount

    # 2. Mở khóa toàn bộ tài khoản bị lockout
    c.execute("UPDATE users SET login_attempts = 0, locked_until = NULL")
    unlocked_users = c.rowcount

    conn.commit()
    conn.close()
    print(f"  ✓ Đã xóa {deleted_orders} đơn hàng thử nghiệm và {deleted_coupons} lượt coupon tạm.")
    print(f"  ✓ Đã mở khóa (unlock) và reset bộ đếm login_attempts cho {unlocked_users} tài khoản.")
except Exception as e:
    print(f"  [!] Lỗi khi làm mới CSDL: {e}")
EOF
fi

# Hiển thị bảng trạng thái sau khi làm mới
echo -e "\n${BLUE}[TRẠNG THÁI CSDL SAU KHI LÀM MỚI]${NC}"
python3 "$HW05_DIR/.agents/skills/performance-testing-coach/scripts/manage_sut_db.py" status

echo -e "\n${GREEN}${BOLD}=================================================================="
echo " [SUCCESS] CSDL ĐÃ ĐƯỢC LÀM MỚI THÀNH CÔNG!"
if [ "$MODE" = "soft" ]; then
    echo " Hệ thống sạch sẽ, sẵn sàng cho bài test tiếp theo."
else
    echo " CSDL đã trở về trạng thái xuất xưởng mặc định của SUT."
fi
echo -e "==================================================================${NC}"
