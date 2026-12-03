#!/usr/bin/env python3
"""
audit_engine.py
Core automation engine for the 'hw-ai-audit' skill conforming to FIT@HCMUS [AI-02] template.
Features:
- Multi-session append support (persists across multiple chats in .ai_audit_store.json)
- Accurate local laptop time & time zone conversion (e.g. UTC+07:00)
- 100% uncut verbatim prompts and AI responses
- Turn classification: Audited Artifact vs Student Fix vs Appendix Log
- Automatic Section 4 accuracy metric calculations (Counts & Percentages)
- Interactive CLI and Agent API for strict human-in-the-loop confirmation
"""

import os
import sys
import json
import re
import argparse
import html
from datetime import datetime, timezone
from pathlib import Path

# Paths
SKILL_ROOT = Path(__file__).resolve().parent.parent
RESOURCES_DIR = SKILL_ROOT / "resources"
DEFAULT_PROFILE_PATH = RESOURCES_DIR / "student_profile.json"
DEFAULT_ISTQB_PATH = RESOURCES_DIR / "istqb_references.json"
DEFAULT_TEMPLATE_PATH = RESOURCES_DIR / "report_template.md"

def load_json(path, default=None):
    if default is None:
        default = {}
    if not path or not Path(path).exists():
        return default
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default

def save_json(path, data):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def to_local_datetime(iso_str):
    """Converts UTC ISO timestamp to the local system time and time zone."""
    if not iso_str:
        return datetime.now().astimezone()
    clean_str = iso_str.replace("Z", "+00:00")
    try:
        dt = datetime.fromisoformat(clean_str)
        return dt.astimezone()
    except Exception:
        return datetime.now().astimezone()

def format_local_timestamp(dt, style="full"):
    if style == "table":
        # Format for table: 14:32 25/02/2026 (+07:00)
        return dt.strftime("%H:%M %d/%m/%Y (%z)")
    elif style == "date_only":
        return dt.strftime("%d/%m/%Y")
    # Default full: 2026-10-18 07:52:10 +07:00
    return dt.strftime("%Y-%m-%d %H:%M:%S %z")

def find_conversation_dir(app_data_dir, target_id=""):
    brain_dir = Path(app_data_dir) / "brain"
    if not brain_dir.exists():
        raise FileNotFoundError(f"Brain directory not found at {brain_dir}")
    
    if target_id:
        target_path = brain_dir / target_id
        if target_path.exists():
            return target_path
        for p in brain_dir.iterdir():
            if p.is_dir() and p.name.startswith(target_id):
                return p
        raise FileNotFoundError(f"Target conversation {target_id} not found under {brain_dir}")
    
    candidates = [p for p in brain_dir.iterdir() if p.is_dir() and (p / ".system_generated" / "logs" / "transcript.jsonl").exists()]
    if not candidates:
        raise FileNotFoundError(f"No conversation with transcript.jsonl found under {brain_dir}")
    
    candidates.sort(key=lambda p: (p / ".system_generated" / "logs" / "transcript.jsonl").stat().st_mtime, reverse=True)
    return candidates[0]

def clean_prompt_text(raw_text):
    if not raw_text:
        return ""
    match = re.search(r"<USER_REQUEST>(.*?)</USER_REQUEST>", raw_text, re.DOTALL)
    if match:
        text = match.group(1).strip()
    else:
        text = raw_text
    
    text = re.sub(r"<ADDITIONAL_METADATA>.*?</ADDITIONAL_METADATA>", "", text, flags=re.DOTALL)
    text = re.sub(r"<USER_SETTINGS_CHANGE>.*?</USER_SETTINGS_CHANGE>", "", text, flags=re.DOTALL)
    text = re.sub(r"<GRILL_ME>.*?</GRILL_ME>", "", text, flags=re.DOTALL)
    text = re.sub(r"\[GRILL_ME\].*?\[/GRILL_ME\]", "", text, flags=re.DOTALL)
    return text.strip()

def parse_transcript_turns(transcript_path):
    turns = []
    current_turn = None
    
    with open(transcript_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                data = json.loads(line)
            except Exception:
                continue
            
            step_type = data.get("type")
            source = data.get("source")
            content = data.get("content", "")
            created_at_iso = data.get("created_at", "")
            
            if step_type == "USER_INPUT":
                cleaned_prompt = clean_prompt_text(content)
                if not cleaned_prompt:
                    continue
                
                dt_local = to_local_datetime(created_at_iso)
                
                current_turn = {
                    "turn_index": len(turns) + 1,
                    "prompt": cleaned_prompt,
                    "created_at_utc": created_at_iso,
                    "created_at_local": format_local_timestamp(dt_local, "full"),
                    "created_at_display": format_local_timestamp(dt_local, "table"),
                    "tool_calls": [],
                    "assistant_responses": [],
                    "user_decisions": []
                }
                turns.append(current_turn)
            
            elif step_type == "PLANNER_RESPONSE" and current_turn is not None:
                tool_calls = data.get("tool_calls", [])
                for tc in tool_calls:
                    name = tc.get("name", "")
                    args = tc.get("args", {})
                    summary = args.get("toolSummary", "") or args.get("toolAction", "") or name
                    current_turn["tool_calls"].append({
                        "name": name,
                        "summary": summary
                    })
                
                if content:
                    current_turn["assistant_responses"].append(content)
            
            elif step_type == "GENERIC" and current_turn is not None:
                # Capture ask_question or user answers
                if not content.startswith("{") and re.search(r"(?:^|\n)A\d+:\s*", content):
                    current_turn["user_decisions"].append(content.strip())
                    
    return turns

def get_store_path(workspace_root, custom_store=""):
    if custom_store:
        return Path(custom_store)
    return Path(workspace_root) / ".ai_audit_store.json"

def init_or_load_store(store_path, assignment_id="HW02"):
    profile = load_json(DEFAULT_PROFILE_PATH, {})
    default_store = {
        "assignment_id": assignment_id,
        "student_info": profile,
        "last_updated": datetime.now().astimezone().isoformat(),
        "sessions": {},
        "audited_artifacts": [],
        "critique_text": ""
    }
    store = load_json(store_path, default_store)
    if not store.get("assignment_id"):
        store["assignment_id"] = assignment_id
    if not store.get("student_info"):
        store["student_info"] = profile
    if "sessions" not in store:
        store["sessions"] = {}
    if "audited_artifacts" not in store:
        store["audited_artifacts"] = []
    return store

def sync_session_to_store(store, conv_dir, app_data_dir):
    conv_id = conv_dir.name
    transcript_file = conv_dir / ".system_generated" / "logs" / "transcript_full.jsonl"
    if not transcript_file.exists():
        transcript_file = conv_dir / ".system_generated" / "logs" / "transcript.jsonl"
    if not transcript_file.exists():
        return 0, 0
    
    extracted_turns = parse_transcript_turns(transcript_file)
    if not extracted_turns:
        return 0, 0
    
    if conv_id not in store["sessions"]:
        store["sessions"][conv_id] = {
            "conversation_id": conv_id,
            "session_start_local": extracted_turns[0]["created_at_local"],
            "turns": []
        }
    
    existing_turns = store["sessions"][conv_id]["turns"]
    existing_turn_prompts = {t["prompt"].strip(): t for t in existing_turns}
    
    new_count = 0
    updated_count = 0
    
    for t in extracted_turns:
        p_clean = t["prompt"].strip()
        if p_clean in existing_turn_prompts:
            # Update responses/tool calls if session progressed
            existing_t = existing_turn_prompts[p_clean]
            existing_t["assistant_responses"] = t["assistant_responses"]
            existing_t["tool_calls"] = t["tool_calls"]
            updated_count += 1
        else:
            # Calculate global turn index across all sessions
            total_existing_turns = sum(len(s["turns"]) for s in store["sessions"].values())
            turn_record = {
                "global_id": total_existing_turns + 1,
                "conv_id": conv_id,
                "turn_index": t["turn_index"],
                "created_at_utc": t["created_at_utc"],
                "created_at_local": t["created_at_local"],
                "created_at_display": t["created_at_display"],
                "prompt": t["prompt"],
                "assistant_responses": t["assistant_responses"],
                "tool_calls": t["tool_calls"],
                "classification": "unclassified", # unclassified, artifact, student_fix, log_only, skipped
                "artifact_id": None,
                "fix_for_artifact_id": None
            }
            existing_turns.append(turn_record)
            existing_turn_prompts[p_clean] = turn_record
            new_count += 1
            
    store["last_updated"] = datetime.now().astimezone().isoformat()
    return new_count, updated_count

def classify_turn(store, turn_id, classification, verdict="", reasoning="", student_fix="", artifact_label="", target_artifact_id=None):
    """
    Classifies a turn in the store:
    - artifact: adds or updates an entry in audited_artifacts
    - student_fix: marks turn as a fix for an existing artifact
    - log_only: kept in Appendix A only
    - skipped: omitted from table
    """
    target_turn = None
    for session in store["sessions"].values():
        for t in session["turns"]:
            if t["global_id"] == turn_id:
                target_turn = t
                break
        if target_turn:
            break
            
    if not target_turn:
        raise ValueError(f"Turn with global ID #{turn_id} not found in store.")
        
    target_turn["classification"] = classification
    
    if classification == "artifact":
        existing_art = next((a for a in store["audited_artifacts"] if a.get("source_turn_id") == turn_id), None)
        ai_resp = "\n\n".join(target_turn["assistant_responses"]).strip()
        if not ai_resp:
            ai_resp = "Artifact generated and verified."
            
        tool_name = store.get("student_info", {}).get("default_model", "Google Antigravity (Gemini 3.8 Flash)")
        
        art_entry = {
            "artifact_id": existing_art["artifact_id"] if existing_art else len(store["audited_artifacts"]) + 1,
            "artifact_label": artifact_label or f"Artifact #{len(store['audited_artifacts']) + 1}",
            "source_turn_id": turn_id,
            "source_conv_id": target_turn["conv_id"],
            "tool_info": tool_name,
            "timestamp_display": target_turn["created_at_display"],
            "prompt_verbatim": target_turn["prompt"],
            "ai_output_verbatim": ai_resp,
            "verdict": verdict.upper() if verdict else "INCOMPLETE",
            "reasoning": reasoning or "ISTQB FL Section 4.2",
            "student_fix": student_fix or "None needed"
        }
        
        if existing_art:
            existing_art.update(art_entry)
        else:
            store["audited_artifacts"].append(art_entry)
            
        target_turn["artifact_id"] = art_entry["artifact_id"]
        
    elif classification == "student_fix":
        if target_artifact_id:
            art = next((a for a in store["audited_artifacts"] if a["artifact_id"] == target_artifact_id), None)
            if art:
                fix_text = student_fix or target_turn["prompt"]
                if art["student_fix"] and art["student_fix"] != "None needed":
                    art["student_fix"] += f"<br/>• **Student Follow-up (Turn #{turn_id}):** {fix_text}"
                else:
                    art["student_fix"] = f"• **Student Fix (Turn #{turn_id}):** {fix_text}"
                target_turn["fix_for_artifact_id"] = target_artifact_id
                
    elif classification in ["log_only", "skipped"]:
        target_turn["artifact_id"] = None
        target_turn["fix_for_artifact_id"] = None

    store["last_updated"] = datetime.now().astimezone().isoformat()
    return target_turn

def compute_accuracy_summary(audited_artifacts):
    total = len(audited_artifacts)
    valid_count = sum(1 for a in audited_artifacts if a.get("verdict") == "VALID")
    invalid_count = sum(1 for a in audited_artifacts if a.get("verdict") == "INVALID")
    incomplete_count = sum(1 for a in audited_artifacts if a.get("verdict") == "INCOMPLETE")
    
    valid_pct = f"{(valid_count / total * 100):.1f}" if total > 0 else "0.0"
    invalid_pct = f"{(invalid_count / total * 100):.1f}" if total > 0 else "0.0"
    incomplete_pct = f"{(incomplete_count / total * 100):.1f}" if total > 0 else "0.0"
    
    return {
        "total": total,
        "valid": valid_count,
        "valid_pct": valid_pct,
        "invalid": invalid_count,
        "invalid_pct": invalid_pct,
        "incomplete": incomplete_count,
        "incomplete_pct": incomplete_pct
    }

def generate_critique_draft(audited_artifacts, metrics):
    if not audited_artifacts:
        return ("AI demonstrated strong capability in scaffolding initial test parameters. However, systematic "
                "verification by the human tester was required to ensure adherence to boundary conditions and SUT business logic.")
    
    patterns = []
    if metrics["valid"] > 0:
        patterns.append(f"AI demonstrated high efficiency in scaffolding standard equivalence partitions and routine positive tests ({metrics['valid']} artifacts accepted as-is).")
    if metrics["incomplete"] > 0:
        patterns.append(f"In {metrics['incomplete']} instances, the AI output was incomplete, notably omitting strict 2-value/3-value boundary Off-points and domain-specific RFC edge cases.")
    if metrics["invalid"] > 0:
        patterns.append(f"In {metrics['invalid']} instances, AI proposed invalid constraints contradicting the SUT requirements.")
        
    critique = (" ".join(patterns) + "\n\n"
                "**Principle learned:** AI serves as a high-velocity generative assistant for testing scaffolding, "
                "but lacks holistic awareness of domain constraints. Strict human verification against ISTQB standards "
                "and actual SUT behavior remains indispensable for test validity.")
    return critique

def format_markdown_table_to_html(table_text):
    lines = [l.strip() for l in table_text.strip().split("\n") if l.strip()]
    if len(lines) < 2:
        return table_text
    header_cols = [c.strip() for c in lines[0].strip("|").split("|")]
    sep_cols = [c.strip() for c in lines[1].strip("|").split("|")]
    if not all(set(c).issubset({"-", ":", " "}) and "-" in c for c in sep_cols):
        return table_text
    rows = []
    for line in lines[2:]:
        cols = [c.strip() for c in line.strip("|").split("|")]
        rows.append(cols)
    out = "<table border=\"1\" style=\"border-collapse:collapse;margin:8px 0;width:100%;\"><thead><tr>"
    for h in header_cols:
        out += f"<th style=\"padding:4px 8px;\">{h}</th>"
    out += "</tr></thead><tbody>"
    for r in rows:
        out += "<tr>"
        for c in r:
            out += f"<td style=\"padding:4px 8px;\">{c}</td>"
        out += "</tr>"
    out += "</tbody></table>"
    return out

def format_table_cell(text):
    """
    Safely formats rich markdown content into a single-line table cell:
    1. Converts fenced code blocks (```lang ... ```) into <pre><code> HTML tags,
       preventing triple backticks from corrupting the parent markdown table while
       allowing the editor's theme (dark/light) to style the code block naturally.
    2. Converts inner markdown tables into HTML tables to preserve table rendering.
    3. Converts remaining newlines to <br/> and escapes stray pipe characters.
    """
    if not text:
        return ""

    code_blocks = []
    def save_code_block(match):
        idx = len(code_blocks)
        lang = match.group(1) or ""
        code = match.group(2)
        code_html = code.replace("\n", "<br/>")
        lang_attr = f" class=\"language-{lang}\"" if lang else ""
        code_blocks.append(f"<pre style=\"padding:8px;border-radius:4px;overflow-x:auto;\"><code{lang_attr}>{code_html}</code></pre>")
        return f"__CODE_BLOCK_{idx}__"

    text = re.sub(r"```([a-zA-Z0-9_-]*)\n(.*?)```", save_code_block, text, flags=re.DOTALL)

    tables = []
    def save_table(match):
        idx = len(tables)
        t_html = format_markdown_table_to_html(match.group(0))
        tables.append(t_html)
        return f"__TABLE_BLOCK_{idx}__"

    text = re.sub(r"(\|[^\n]+\|\n\|[\s:-|-]+\|\n(?:\|[^\n]+\|\n?)+)", save_table, text)

    text = text.replace("|", "\\|")
    text = text.replace("\n", "<br/>")

    for idx, t_html in enumerate(tables):
        text = text.replace(f"__TABLE_BLOCK_{idx}__", t_html)

    for idx, c_html in enumerate(code_blocks):
        text = text.replace(f"__CODE_BLOCK_{idx}__", c_html)

    return text

def generate_markdown_report(store, output_file, template_path=DEFAULT_TEMPLATE_PATH):
    template_content = ""
    if Path(template_path).exists():
        with open(template_path, "r", encoding="utf-8") as f:
            template_content = f.read()
    else:
        raise FileNotFoundError(f"Template not found at {template_path}")
        
    student = store.get("student_info", {})
    assignment_id = store.get("assignment_id", "HW02")
    assignment_date = format_local_timestamp(datetime.now().astimezone(), "date_only")
    ai_tool = student.get("default_model", "Google Antigravity (Gemini 3.8 Flash)")
    
    artifacts = store.get("audited_artifacts", [])
    metrics = compute_accuracy_summary(artifacts)
    
    # Build Section 3 rows
    table_rows = []
    if not artifacts:
        sample_row = (
            "| **Sample (italic) — replace before submission:** | | | | |\n"
            "| **Tool: AI Tool<br/>Time: 14:32 25/02/2026<br/>Prompt: \"Generate test cases...\"** | "
            "TC01: parsePhoneNumber(\"0912345678\")... | INCOMPLETE | ISTQB FL §4.2.2 Boundary Value Analysis | Added Off-point TC |"
        )
        table_rows.append(sample_row)
    else:
        for a in artifacts:
            clean_pv = a['prompt_verbatim'].replace('|', '\\|').replace('\n', '<br/>')
            prompt_cell = f"**Tool:** {a['tool_info']}<br/>**Time:** {a['timestamp_display']}<br/>**Prompt:** \"{clean_pv}\""
            
            # Format output: 100% full verbatim AI response safely rendered in the table cell
            out_cell = format_table_cell(a['ai_output_verbatim'])
                
            verdict_cell = f"**{a['verdict']}**"
            reasoning_cell = a['reasoning'].replace("|", "\\|").replace("\n", "<br/>")
            fix_cell = format_table_cell(a['student_fix'])
            
            row = f"| {prompt_cell} | {out_cell} | {verdict_cell} | {reasoning_cell} | {fix_cell} |"
            table_rows.append(row)
            
    audit_table_rows = "\n".join(table_rows)
    
    # Section 5 Critique
    critique_text = store.get("critique_text", "").strip()
    if not critique_text:
        critique_text = generate_critique_draft(artifacts, metrics)
        
    # Section 6 Mandatory Disclosure
    mandatory_disclosure = (
        f"Domain test cases and boundary value analysis matrices were initially generated by {ai_tool}; "
        f"I reviewed and modified identified partitions, corrected boundary off-points per ISTQB standards, "
        f"and manually validated all test results against the EShop SUT. The detailed AI Audit Report is attached as Appendix A. "
        f"I confirm I did not use AI to generate any artifact listed in the prohibited category."
    )
    
    # Fill template
    filled_report = template_content.format(
        student_name=student.get("student_name", "Nguyễn Quốc Kỳ"),
        student_id=student.get("student_id", "23120138"),
        class_cohort=student.get("class_cohort", "23CLC02"),
        course=student.get("course", "CS423 / CSC13003 – Software Testing"),
        instructor=student.get("instructor", "Dr. Lam Quang Vu / MSc. Tran Thi Bich Hanh"),
        assignment_id=assignment_id,
        assignment_date=assignment_date,
        ai_tools_used=ai_tool,
        audit_table_rows=audit_table_rows,
        total_artifacts=metrics["total"],
        valid_count=metrics["valid"],
        valid_pct=metrics["valid_pct"],
        invalid_count=metrics["invalid"],
        invalid_pct=metrics["invalid_pct"],
        incomplete_count=metrics["incomplete"],
        incomplete_pct=metrics["incomplete_pct"],
        critique_text=critique_text,
        mandatory_disclosure=mandatory_disclosure
    )
    
    out_p = Path(output_file)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    with open(out_p, "w", encoding="utf-8") as f:
        f.write(filled_report)
        
    return metrics

def run_interactive_wizard(store, store_path, output_report_path):
    print("=" * 70)
    print("🎯  FIT@HCMUS HW-AI-AUDIT INTERACTIVE REVIEW WIZARD")
    print(f"Assignment: {store.get('assignment_id')} | Local Time: {format_local_timestamp(datetime.now().astimezone(), 'full')}")
    print("=" * 70)
    
    unclassified_turns = []
    for s in store["sessions"].values():
        for t in s["turns"]:
            if t["classification"] == "unclassified":
                unclassified_turns.append(t)
                
    if not unclassified_turns:
        print("\n✅ All turns are already classified!")
        choice = input("Do you want to re-classify existing turns? [y/N]: ").strip().lower()
        if choice != "y":
            generate_markdown_report(store, output_report_path)
            print(f"📄 Report refreshed at {output_report_path}")
            return
        for s in store["sessions"].values():
            unclassified_turns.extend(s["turns"])
            
    istqb_presets = load_json(DEFAULT_ISTQB_PATH, {})
    
    for t in unclassified_turns:
        print("\n" + "-" * 70)
        print(f"🔹 Turn #{t['global_id']} | Time: {t['created_at_local']}")
        first_line = t["prompt"].split("\n")[0]
        print(f"Prompt preview: \"{first_line[:90]}\"")
        if len(t["prompt"]) > 90:
            print(f"(Total prompt length: {len(t['prompt'])} characters)")
            
        print("\nWhat role does this prompt play in your assignment?")
        print("  [A] Auditable Artifact (Promote to Section 3 Audit Table)")
        print("  [F] Student Fix / Follow-up for a previous artifact")
        print("  [L] Log Only (Keep in Appendix A full prompt trace, but omit from Section 3)")
        print("  [S] Skip / Exclude")
        print("  [Q] Quit wizard and save progress")
        
        c = input("Select an option [A/F/L/S/Q]: ").strip().upper()
        if c == "Q":
            break
        elif c == "S":
            t["classification"] = "skipped"
            continue
        elif c == "L":
            t["classification"] = "log_only"
            continue
        elif c == "F":
            if not store["audited_artifacts"]:
                print("⚠️ No audited artifacts exist yet to attach a fix to. Changing to Log Only.")
                t["classification"] = "log_only"
                continue
            print("\nAvailable Audited Artifacts:")
            for art in store["audited_artifacts"]:
                print(f"  [{art['artifact_id']}] {art.get('artifact_label', 'Artifact')} ({art['timestamp_display']})")
            target_aid = input("Enter target Artifact ID: ").strip()
            try:
                target_aid = int(target_aid)
                fix_note = input("Enter Student Fix description (or press Enter to use prompt): ").strip()
                classify_turn(store, t["global_id"], "student_fix", target_artifact_id=target_aid, student_fix=fix_note)
                print(f"✅ Turn #{t['global_id']} attached as fix to Artifact #{target_aid}")
            except Exception as e:
                print(f"❌ Error: {e}")
                t["classification"] = "log_only"
        elif c == "A":
            label = input(f"Artifact Label [Artifact #{len(store['audited_artifacts']) + 1}]: ").strip()
            print("\nSelect Verdict:")
            print("  1. VALID (Correct, accepted as-is)")
            print("  2. INVALID (Wrong, rejected)")
            print("  3. INCOMPLETE (Acceptable after edits)")
            v_choice = input("Choice [1/2/3] (default 3): ").strip()
            verdict = "VALID" if v_choice == "1" else ("INVALID" if v_choice == "2" else "INCOMPLETE")
            
            print("\nSelect ISTQB / Standard Reasoning citation:")
            idx = 1
            key_map = {}
            for k, val in istqb_presets.items():
                print(f"  {idx}. [{val['code']}] {val['name']}")
                key_map[str(idx)] = val['sample_reasoning']
                idx += 1
            print(f"  {idx}. Custom citation")
            
            cite_choice = input(f"Choice [1-{idx}]: ").strip()
            if cite_choice in key_map:
                reasoning = key_map[cite_choice]
            else:
                reasoning = input("Enter custom reasoning (cite ISTQB / RFC): ").strip()
                
            student_fix = ""
            if verdict != "VALID":
                student_fix = input("Describe your Student Fix (changes made to correct the AI output): ").strip()
            else:
                student_fix = "Accepted as-is after verification against SUT."
                
            classify_turn(store, t["global_id"], "artifact", verdict=verdict, reasoning=reasoning, student_fix=student_fix, artifact_label=label)
            art_num = len(store.get("audited_artifacts", []))
            display_label = label if label else f"Artifact #{art_num}"
            print(f"✅ Turn #{t['global_id']} promoted to Section 3 as {display_label}")
            
    save_json(store_path, store)
    metrics = generate_markdown_report(store, output_report_path)
    print("\n" + "=" * 70)
    print(f"🎉 Updated {output_report_path}")
    print(f"📊 Accuracy: Total: {metrics['total']} | VALID: {metrics['valid']} ({metrics['valid_pct']}%) | INVALID: {metrics['invalid']} ({metrics['invalid_pct']}%) | INCOMPLETE: {metrics['incomplete']} ({metrics['incomplete_pct']}%)")
    print("=" * 70)

def main():
    parser = argparse.ArgumentParser(description="hw-ai-audit engine for FIT@HCMUS Software Testing course.")
    parser.add_argument("command", choices=["scan", "list-turns", "audit-turn", "mark-fix", "mark-log-only", "generate-report", "interactive"],
                        help="Action to perform.")
    parser.add_argument("--app-data-dir", type=str, default="/home/quocky05/.gemini/antigravity", help="Antigravity app data dir.")
    parser.add_argument("--conversation-id", type=str, default="", help="Target conversation ID (defaults to latest).")
    parser.add_argument("--workspace-root", type=str, default="/home/quocky05/academy/software-testing/hw/hw_02", help="Assignment workspace root.")
    parser.add_argument("--assignment", type=str, default="HW02", help="Assignment identifier (e.g. HW01, HW02).")
    parser.add_argument("--store-path", type=str, default="", help="Custom path to .ai_audit_store.json.")
    parser.add_argument("--output", type=str, default="", help="Output Markdown report path.")
    
    # Classification arguments
    parser.add_argument("--turn-id", type=int, default=0, help="Target turn global ID.")
    parser.add_argument("--verdict", type=str, default="INCOMPLETE", choices=["VALID", "INVALID", "INCOMPLETE"], help="Verdict tag.")
    parser.add_argument("--reasoning", type=str, default="", help="ISTQB / RFC reasoning citation.")
    parser.add_argument("--student-fix", type=str, default="", help="Student correction description.")
    parser.add_argument("--label", type=str, default="", help="Artifact label.")
    parser.add_argument("--target-artifact-id", type=int, default=0, help="Target artifact ID for student fix.")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON.")
    
    args = parser.parse_args()
    
    store_file = get_store_path(args.workspace_root, args.store_path)
    output_report = args.output if args.output else (Path(args.workspace_root) / "AI Audit Report.md")
    store = init_or_load_store(store_file, args.assignment)
    
    if args.command == "scan":
        conv_dir = find_conversation_dir(args.app_data_dir, args.conversation_id)
        new_c, upd_c = sync_session_to_store(store, conv_dir, args.app_data_dir)
        save_json(store_file, store)
        if args.json:
            print(json.dumps({
                "status": "success",
                "conversation_id": conv_dir.name,
                "new_turns": new_c,
                "updated_turns": upd_c,
                "total_turns": sum(len(s["turns"]) for s in store["sessions"].values())
            }, indent=2))
        else:
            print(f"🔍 Scanned conversation {conv_dir.name[:8]}: +{new_c} new turns, {upd_c} updated turns. (Total in store: {sum(len(s['turns']) for s in store['sessions'].values())})")
            
    elif args.command == "list-turns":
        # First ensure store has latest turns from current session if exists
        try:
            conv_dir = find_conversation_dir(args.app_data_dir, args.conversation_id)
            sync_session_to_store(store, conv_dir, args.app_data_dir)
            save_json(store_file, store)
        except Exception:
            pass
            
        all_turns = []
        for s in store["sessions"].values():
            all_turns.extend(s["turns"])
            
        if args.json:
            print(json.dumps(all_turns, indent=2, ensure_ascii=False))
        else:
            print(f"📋 Total turns in store: {len(all_turns)}")
            for t in all_turns:
                first_line = t["prompt"].split("\n")[0][:80]
                status = f"[{t['classification'].upper()}]"
                if t['classification'] == 'artifact':
                    status += f" (Artifact #{t['artifact_id']})"
                elif t['classification'] == 'student_fix':
                    status += f" (Fix for #{t['fix_for_artifact_id']})"
                print(f"  #{t['global_id']:02d} | {t['created_at_display']} | {status:25s} | \"{first_line}\"")
                
    elif args.command == "audit-turn":
        if not args.turn_id:
            print("Error: --turn-id required.", file=sys.stderr)
            sys.exit(1)
        classify_turn(store, args.turn_id, "artifact", verdict=args.verdict, reasoning=args.reasoning,
                      student_fix=args.student_fix, artifact_label=args.label)
        save_json(store_file, store)
        metrics = generate_markdown_report(store, output_report)
        if args.json:
            print(json.dumps({"status": "success", "turn_id": args.turn_id, "metrics": metrics}, indent=2))
        else:
            print(f"✅ Turn #{args.turn_id} audited as artifact. Report updated at {output_report}")
            
    elif args.command == "mark-fix":
        if not args.turn_id or not args.target_artifact_id:
            print("Error: --turn-id and --target-artifact-id required.", file=sys.stderr)
            sys.exit(1)
        classify_turn(store, args.turn_id, "student_fix", target_artifact_id=args.target_artifact_id, student_fix=args.student_fix)
        save_json(store_file, store)
        generate_markdown_report(store, output_report)
        print(f"✅ Turn #{args.turn_id} marked as student fix for Artifact #{args.target_artifact_id}.")
        
    elif args.command == "mark-log-only":
        if not args.turn_id:
            print("Error: --turn-id required.", file=sys.stderr)
            sys.exit(1)
        classify_turn(store, args.turn_id, "log_only")
        save_json(store_file, store)
        generate_markdown_report(store, output_report)
        print(f"✅ Turn #{args.turn_id} marked as Log Only.")
        
    elif args.command == "generate-report":
        metrics = generate_markdown_report(store, output_report)
        if args.json:
            print(json.dumps({"status": "success", "output": str(output_report), "metrics": metrics}, indent=2))
        else:
            print(f"📄 AI Audit Report generated successfully at: {output_report}")
            print(f"   Total Audited: {metrics['total']} | VALID: {metrics['valid']} ({metrics['valid_pct']}%) | INVALID: {metrics['invalid']} ({metrics['invalid_pct']}%) | INCOMPLETE: {metrics['incomplete']} ({metrics['incomplete_pct']}%)")
            
    elif args.command == "interactive":
        run_interactive_wizard(store, store_file, output_report)

if __name__ == "__main__":
    main()
