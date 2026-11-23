#!/usr/bin/env python3
"""Công cụ giám sát và ghi log tài nguyên (CPU %, RAM RSS MB, Threads) của tiến trình backend.

Bổ sung dữ liệu định lượng cho screenshot màn hình, phục vụ phân tích ngưỡng bền và Memory Leak.

Cài đặt phụ thuộc:
  pip install psutil

Cách dùng:
  python monitor_resources.py --match "server.js" --out logs/load-resources.csv --interval 3
  python monitor_resources.py --pid 12345 --out logs/endurance-resources.csv
"""

import argparse
import csv
import os
import sys
import time
from datetime import datetime

try:
    import psutil
except ImportError:
    sys.exit("LỖI: Chưa cài đặt thư viện 'psutil'. Vui lòng chạy: pip install psutil")


def find_process_by_match(pattern):
    """Tìm tiến trình backend dựa trên chuỗi lệnh command line."""
    current_pid = os.getpid()
    for proc in psutil.process_iter(["pid", "name", "cmdline"]):
        if proc.info["pid"] == current_pid:
            continue
        cmd_text = " ".join(proc.info["cmdline"] or [proc.info["name"] or ""]).lower()
        if pattern.lower() in cmd_text and "monitor_resources" not in cmd_text:
            return proc
    return None


def main():
    ap = argparse.ArgumentParser(description="Ghi log tài nguyên CPU/RAM của tiến trình backend ra file CSV")
    ap.add_argument("--pid", type=int, help="PID cụ thể của tiến trình backend")
    ap.add_argument("--match", default="server.js", help="Chuỗi từ khóa nhận diện backend trong cmdline (mặc định 'server.js')")
    ap.add_argument("--out", required=True, help="Đường dẫn file CSV xuất dữ liệu")
    ap.add_argument("--interval", type=float, default=3.0, help="Khoảng thời gian lấy mẫu (giây)")
    args = ap.parse_args()

    target_proc = psutil.Process(args.pid) if args.pid else find_process_by_match(args.match)
    if not target_proc:
        sys.exit(f"LỖI: Không tìm thấy tiến trình backend nào khớp với từ khóa '{args.match}'. Hãy khởi động SUT trước.")

    out_path = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    print(f"[*] Bắt đầu theo dõi tiến trình PID {target_proc.pid}: {' '.join(target_proc.cmdline())[:80]}")
    print(f"[*] Ghi dữ liệu vào: {out_path} (Chu kỳ lấy mẫu: {args.interval}s). Bấm Ctrl+C để dừng.")

    max_rss = 0.0
    max_cpu = 0.0

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "cpu_percent", "rss_mb", "num_threads"])

        try:
            while True:
                total_cpu = 0.0
                total_rss_bytes = 0
                total_threads = 0

                try:
                    procs = [target_proc] + target_proc.children(recursive=True)
                except psutil.NoSuchProcess:
                    print("\n[!] Tiến trình backend đã kết thúc.")
                    break

                for p in procs:
                    try:
                        total_cpu += p.cpu_percent(interval=None)
                        total_rss_bytes += p.memory_info().rss
                        total_threads += p.num_threads()
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        pass

                rss_mb = round(total_rss_bytes / (1024 * 1024), 2)
                cpu_pct = round(total_cpu, 1)

                if rss_mb > max_rss:
                    max_rss = rss_mb
                if cpu_pct > max_cpu:
                    max_cpu = cpu_pct

                now_iso = datetime.now().isoformat(timespec="seconds")
                writer.writerow([now_iso, cpu_pct, rss_mb, total_threads])
                f.flush()

                time.sleep(args.interval)
        except KeyboardInterrupt:
            print("\n[*] Đã nhận tín hiệu dừng giám sát.")

    print("\n" + "=" * 60)
    print(" KẾT QUẢ ĐO LƯỜNG TÀI NGUYÊN TỔNG HỢP")
    print("=" * 60)
    print(f"Memory Ceiling (Đỉnh RAM RSS) : {max_rss} MB")
    print(f"Peak CPU Utilization          : {max_cpu} %")
    print(f"File log đã lưu tại           : {out_path}")


if __name__ == "__main__":
    main()
