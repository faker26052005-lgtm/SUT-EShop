#!/usr/bin/env python3
"""Tiện ích quản lý Database SQLite của SUT EShop phục vụ Performance Testing.

Chức năng:
1. `seed --users N`: Tạo N tài khoản kiểm thử độc lập vào SQLite và tự động xuất các file:
   - `data/users.csv` (email, password)
   - `data/products.csv` (product_id, product_name, price)
   - `data/checkout.csv` (shipping_address, total_amount)
2. `unlock`: Mở khóa toàn bộ tài khoản bị khóa (lockout) do nhập sai mật khẩu hoặc bị quá tải:
   `UPDATE users SET login_attempts = 0, locked_until = NULL;`
3. `status`: Hiển thị số lượng user, số user bị khóa, số đơn hàng đã tạo trong SQLite.

Cách dùng:
  python manage_sut_db.py seed --users 200
  python manage_sut_db.py unlock
  python manage_sut_db.py status
"""

import argparse
import csv
import os
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

# Tìm vị trí database.sqlite của backend SUT
POSSIBLE_DB_PATHS = [
    Path("../../../../backend/database.sqlite"),
    Path("../../../backend/database.sqlite"),
    Path("backend/database.sqlite"),
    Path("../../backend/database.sqlite"),
    Path("/home/quocky05/academy/software-testing/seminar/SUT-EShop/backend/database.sqlite"),
]


def resolve_db_path(custom_path=None):
    if custom_path:
        p = Path(custom_path)
        if p.exists():
            return p
    for p in POSSIBLE_DB_PATHS:
        if p.exists():
            return p.resolve()
    # Nếu chưa thấy, trả về đường dẫn mặc định
    return POSSIBLE_DB_PATHS[0].resolve()


def get_connection(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def seed_data(db_path, num_users, output_dir):
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"[*] Kết nối tới database: {db_path}")
    conn = get_connection(db_path)
    cursor = conn.cursor()

    # 1. Tạo N user kiểm thử
    print(f"[*] Đang chuẩn bị {num_users} tài khoản kiểm thử...")
    users_data = []
    default_password = "Test1234!"

    # Đảm bảo có user mẫu mặc định
    cursor.execute("SELECT id, email, password FROM users WHERE email = 'test@eshop.com'")
    test_user = cursor.fetchone()
    if not test_user:
        cursor.execute(
            "INSERT INTO users (name, email, password, role, login_attempts) VALUES (?, ?, ?, ?, ?)",
            ("Test User", "test@eshop.com", "Test1234!", "user", 0)
        )
    users_data.append(("test@eshop.com", "Test1234!"))

    for i in range(1, num_users + 1):
        email = f"loaduser_{i:03d}@eshop.com"
        name = f"Load User {i:03d}"
        cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
        row = cursor.fetchone()
        if not row:
            cursor.execute(
                "INSERT INTO users (name, email, password, role, login_attempts, shipping_address) VALUES (?, ?, ?, ?, ?, ?)",
                (name, email, default_password, "user", 0, f"{i} Nguyen Van Cu, Q5, TPHCM")
            )
        users_data.append((email, default_password))

    conn.commit()
    print(f"[*] Đã đảm bảo có ít nhất {len(users_data)} tài khoản hợp lệ trong database.")

    # 2. Xuất data/users.csv
    users_csv_path = out_dir / "users.csv"
    with open(users_csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["email", "password"])
        for u in users_data:
            writer.writerow(u)
    print(f"[OK] Đã xuất file: {users_csv_path} ({len(users_data)} dòng)")

    # 3. Lấy danh sách sản phẩm và xuất data/products.csv
    cursor.execute("SELECT id, name, price FROM products ORDER BY id ASC")
    products = cursor.fetchall()
    if not products:
        print("[!] Bảng products trống! Đang tạo 5 sản phẩm mẫu...")
        sample_prods = [
            ("iPhone 15 Pro Max", 30000000),
            ("Samsung Galaxy S24", 28000000),
            ("MacBook Pro M3", 45000000),
            ("AirPods Pro 2", 6000000),
            ("Keychron Q1", 4000000),
        ]
        for name, price in sample_prods:
            cursor.execute("INSERT INTO products (name, price) VALUES (?, ?)", (name, price))
        conn.commit()
        cursor.execute("SELECT id, name, price FROM products ORDER BY id ASC")
        products = cursor.fetchall()

    products_csv_path = out_dir / "products.csv"
    with open(products_csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["product_id", "product_name", "price"])
        for p in products:
            writer.writerow([p["id"], p["name"], p["price"]])
    print(f"[OK] Đã xuất file: {products_csv_path} ({len(products)} sản phẩm)")

    # 4. Xuất data/checkout.csv
    checkout_csv_path = out_dir / "checkout.csv"
    checkout_payloads = [
        ("227 Nguyen Van Cu, Phuong 4, Quan 5, TP.HCM", 30000000),
        ("123 Le Loi, Ben Nghe, Quan 1, TP.HCM", 28000000),
        ("456 Tran Hung Dao, Quan 5, TP.HCM", 45000000),
        ("789 Dien Bien Phu, Binh Thanh, TP.HCM", 6000000),
        ("12 Vo Van Kiet, Quan 1, TP.HCM", 4000000),
    ]
    with open(checkout_csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["shipping_address", "total_amount"])
        for addr, amount in checkout_payloads:
            writer.writerow([addr, amount])
    print(f"[OK] Đã xuất file: {checkout_csv_path} ({len(checkout_payloads)} mẫu checkout)")

    conn.close()


def unlock_all_users(db_path):
    print(f"[*] Mở khóa tài khoản trên database: {db_path}")
    conn = get_connection(db_path)
    cursor = conn.cursor()

    now_iso = datetime.now().isoformat(timespec="seconds")
    cursor.execute("UPDATE users SET login_attempts = 0, locked_until = NULL")
    affected = cursor.rowcount
    conn.commit()
    conn.close()

    print(f"[OK] Thời điểm: {now_iso}")
    print(f"[OK] Đã mở khóa và reset bộ đếm login_attempts cho {affected} tài khoản.")


def show_status(db_path):
    print(f"[*] Trạng thái hệ thống trên database: {db_path}")
    conn = get_connection(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) AS total FROM users")
    total_users = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) AS locked FROM users WHERE locked_until IS NOT NULL")
    locked_users = cursor.fetchone()["locked"]

    cursor.execute("SELECT COUNT(*) AS total_orders FROM orders")
    total_orders = cursor.fetchone()["total_orders"]

    cursor.execute("SELECT COUNT(*) AS total_products FROM products")
    total_prods = cursor.fetchone()["total_products"]

    conn.close()

    print("\n" + "=" * 50)
    print(" BẢNG TRẠNG THÁI DATABASE SUT ESHOP")
    print("=" * 50)
    print(f"Tổng số tài khoản (Users)    : {total_users}")
    print(f"Số tài khoản đang bị khóa    : {locked_users} (Cần unlock nếu > 0)")
    print(f"Tổng số sản phẩm (Products)  : {total_prods}")
    print(f"Tổng số đơn hàng đã tạo      : {total_orders}")
    print("=" * 50)


def main():
    ap = argparse.ArgumentParser(description="Tiện ích quản lý Database SQLite của SUT EShop")
    ap.add_argument("--db", help="Đường dẫn file database.sqlite (mặc định tự tìm)")

    sub = ap.add_subparsers(dest="cmd", required=True)

    seed_cmd = sub.add_parser("seed", help="Tạo user test và xuất các file data/*.csv")
    seed_cmd.add_argument("--users", type=int, default=200, help="Số lượng user kiểm thử cần tạo (mặc định 200)")
    seed_cmd.add_argument("--out-dir", default="data", help="Thư mục xuất file CSV (mặc định 'data')")

    sub.add_parser("unlock", help="Mở khóa toàn bộ tài khoản bị lockout")
    sub.add_parser("status", help="Hiển thị trạng thái số lượng user, order trong DB")

    args = ap.parse_args()
    db_file = resolve_db_path(args.db)

    if args.cmd == "seed":
        seed_data(db_file, args.users, args.out_dir)
    elif args.cmd == "unlock":
        unlock_all_users(db_file)
    elif args.cmd == "status":
        show_status(db_file)


if __name__ == "__main__":
    main()
