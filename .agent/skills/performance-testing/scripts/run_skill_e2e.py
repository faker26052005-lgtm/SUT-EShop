#!/usr/bin/env python3
"""Single-command end-to-end orchestrator for the performance-testing Agent Skill."""

import argparse
import datetime as dt
import shutil
import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent


def find_jmeter(explicit: str | None) -> str:
    if explicit:
        return explicit
    found = shutil.which("jmeter") or shutil.which("jmeter.bat")
    if found:
        return found
    default_win = Path(r"C:\Tools\apache-jmeter-5.6.3\bin\jmeter.bat")
    if default_win.exists():
        return str(default_win)
    raise FileNotFoundError("JMeter not found in PATH. Pass --jmeter <path-to-jmeter.bat>.")


def run_cmd(cmd: list[str], cwd: Path | None = None) -> None:
    print(f"[RUN] {' '.join(cmd)}")
    subprocess.run(cmd, cwd=str(cwd) if cwd else None, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run full Agent Skill pipeline in one command.")
    parser.add_argument("--spec", required=True, help="Endpoint group JSON spec")
    parser.add_argument("--suite", required=True, help="Isolated suite folder name")
    parser.add_argument("--student-id", default="23120183", help="Student ID prefix")
    parser.add_argument("--profile", choices=["standard", "quick"], default="quick", help="Load profile")
    parser.add_argument("--scenarios", nargs="+", default=["Load"], choices=["Load", "Stress", "Spike", "Endurance"], help="Scenarios to execute")
    parser.add_argument("--jmeter", help="Path to jmeter / jmeter.bat")
    args = parser.parse_args()

    jmeter_bin = find_jmeter(args.jmeter)
    suite_dir = Path("tests/performance/skill-runs") / args.suite
    plans_dir, results_dir = suite_dir / "plans", suite_dir / "results"

    # 1. Generate CSV + 4 JMX plans
    run_cmd([
        sys.executable, str(SCRIPTS_DIR / "generate_plans.py"),
        "--spec", args.spec, "--suite", args.suite,
        "--student-id", args.student_id, "--profile", args.profile,
    ])

    # 2. Validate XML & print trees
    run_cmd([sys.executable, str(SCRIPTS_DIR / "inspect_jmx.py"), str(plans_dir)])

    # 3. Execute selected JMeter scenarios
    today = dt.date.today().strftime("%Y%m%d")
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    jtl_files: list[str] = []
    for sc in args.scenarios:
        jmx = plans_dir / f"{args.student_id}_{sc}_{today}.jmx"
        jtl = results_dir.resolve() / f"{args.student_id}_{sc}_{ts}.jtl"
        html = results_dir.resolve() / f"{args.student_id}_{sc}_{ts}_html"
        run_cmd([jmeter_bin, "-n", "-t", str(jmx.resolve()), "-l", str(jtl), "-e", "-o", str(html)], cwd=plans_dir)
        jtl_files.append(str(jtl))

    # 4. Analyze raw .jtl logs into Markdown report
    report_path = results_dir / "analysis_report.md"
    run_cmd([sys.executable, str(SCRIPTS_DIR / "analyze_jtl.py"), *jtl_files, "--out", str(report_path)])
    print(f"\n[DONE] Full E2E pipeline finished. Report: {report_path}")


if __name__ == "__main__":
    main()
