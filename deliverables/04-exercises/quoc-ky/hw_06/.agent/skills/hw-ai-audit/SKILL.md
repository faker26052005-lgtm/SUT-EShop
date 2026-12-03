---
name: hw-ai-audit
description: >-
  Automates recording, interactive audit, and report generation conforming to the FIT@HCMUS [AI-02]
  AI Audit Report template for Software Testing course homework assignments (HW01-HW06).
  Activate this skill whenever the user asks to record AI usage, audit AI prompts, log AI artifacts,
  or generate the AI Audit Report for homework.
---

# HW AI Audit Skill (`hw-ai-audit`)

This skill automates the extraction, interactive classification, and generation of the **AI Audit Report** conforming strictly to the official FIT@HCMUS **`[AI-02]`** template for CS423 / CSC13003 Software Testing homework assignments (HW01–HW06).

## Key Capabilities

1. **Course-Wide Reusability:** Configurable for any assignment (`HW01`, `HW02`, etc.) with pre-loaded student profiles and ISTQB FL v4.0 / RFC citation presets.
2. **Multi-Session Append Architecture:** Seamlessly accumulates prompts across separate chats into an assignment-level `.ai_audit_store.json` without overwriting or duplicating.
3. **100% Uncut Verbatim Audit Table:** Displays complete, full prompts and verbatim AI responses directly in the Section 3 Audit Table cells without excerpts, summaries, or collapsible `<details>` blocks.
4. **Mandatory Human Confirmation (Human-in-the-Loop):** The agent never modifies or audits a prompt silently. Every candidate turn is confirmed with the student.
5. **Laptop Local Timezone:** Automatically converts UTC timestamps into the student's laptop local time zone (e.g. `+07:00`) for all tables and logs.
6. **Automated Section 4 Metrics:** Computes artifact counts and percentages for `VALID`, `INVALID`, and `INCOMPLETE`.
7. **Critique Synthesis:** Drafts the 200–300 word critique required by HW02 Section 10 based on observed verdicts and ISTQB gaps.

---

## When to Activate

Trigger this skill when the user:
- Asks to *"audit my AI prompts"* or *"record this prompt to the AI Audit Report"*.
- Says *"generate AI audit report"* or *"cập nhật báo cáo AI audit"*.
- Completes a testing technique step (e.g., Domain Testing, BVA) and needs to document the AI interaction.
- Asks to inspect or list recent prompts from the session for audit.

---

## Agent Procedure & Confirmation Protocol

When the user asks you to audit prompts or generate the report, follow these steps:

### Step 1: Scan & List Session Turns

Run the scan command to sync the active Antigravity session transcript into the local store:

```bash
python3 ~/.gemini/config/skills/hw-ai-audit/scripts/audit_engine.py scan --workspace-root <WORKSPACE_DIR> --assignment <HW_ID>
```

Then retrieve the turns:

```bash
python3 ~/.gemini/config/skills/hw-ai-audit/scripts/audit_engine.py list-turns --workspace-root <WORKSPACE_DIR> --json
```

### Step 2: Interactive Human-in-the-Loop Confirmation

**CRITICAL:** Before taking any modifying action or creating report entries, present the detected candidate turns to the user and ask for their decision:

```text
I found the following new prompts from our session:
- Turn #1: "..." (Time: 07:23 18/10/2026 +07:00)
- Turn #2: "..." (Time: 07:35 18/10/2026 +07:00)

For each turn, please confirm how you would like to classify it:
1. [A] Promote to Section 3 as an Audited Artifact:
   - What is the Verdict? (VALID / INVALID / INCOMPLETE)
   - What is the ISTQB/RFC citation? (e.g., ISTQB FL §4.2.2 2-value BVA)
   - What was your Student Fix?
2. [F] Mark as a Student Fix for an earlier artifact (specify target artifact ID).
3. [L] Log Only (Keep in full prompt trace in Appendix A, but omit from Section 3 table).
4. [S] Skip.
```

### Step 3: Apply User Classifications

Once the user confirms:

- **For an Audited Artifact:**
  ```bash
  python3 ~/.gemini/config/skills/hw-ai-audit/scripts/audit_engine.py audit-turn \
    --workspace-root <WORKSPACE_DIR> \
    --turn-id <ID> \
    --verdict <VALID|INVALID|INCOMPLETE> \
    --reasoning "<ISTQB_CITATION>" \
    --student-fix "<STUDENT_FIX>" \
    --label "<ARTIFACT_LABEL>"
  ```

- **For a Student Fix to a prior artifact:**
  ```bash
  python3 ~/.gemini/config/skills/hw-ai-audit/scripts/audit_engine.py mark-fix \
    --workspace-root <WORKSPACE_DIR> \
    --turn-id <ID> \
    --target-artifact-id <TARGET_ARTIFACT_ID> \
    --student-fix "<FIX_DESCRIPTION>"
  ```

- **For Log Only:**
  ```bash
  python3 ~/.gemini/config/skills/hw-ai-audit/scripts/audit_engine.py mark-log-only \
    --workspace-root <WORKSPACE_DIR> \
    --turn-id <ID>
  ```

### Step 4: Generate the Final Report

Recompile the report:

```bash
python3 ~/.gemini/config/skills/hw-ai-audit/scripts/audit_engine.py generate-report \
  --workspace-root <WORKSPACE_DIR> \
  --output "<WORKSPACE_DIR>/AI Audit Report.md"
```

Verify that the output contains:
1. Section 1: Pre-filled student information and local date.
2. Section 2: Instructions.
3. Section 3: 5-column audit table with verbatim prompt, local timestamp, verbatim AI output, verdict, reasoning, and student fix.
4. Section 4: Summary of AI Accuracy with correct counts and percentages.
5. Section 5: AI Critique (200–300 words).
6. Section 6: Mandatory disclosure statement and signature block.

---

## Standalone Terminal Usage (Interactive Wizard)

The student can also run the interactive wizard directly from their terminal:

```bash
python3 ~/.gemini/config/skills/hw-ai-audit/scripts/audit_engine.py interactive --workspace-root ~/academy/software-testing/hw/hw_02
```
