# HW06 – API Testing Compliance Rules (Quốc Kỳ - 23120138)

These rules govern all AI-assisted and manual work inside `deliverables/04-exercises/quoc-ky/hw_06/` on the group repository `https://github.com/faker26052005-lgtm/SUT-EShop`.

---

## 1. Identity, Scope & Group-Repo Isolation

- **Student ID:** `23120138`
- **Repository:** `https://github.com/faker26052005-lgtm/SUT-EShop`
- **Execution Tooling:** Postman + Newman (`newman-reporter-htmlextra`) against local EShop SUT (`http://localhost:3000`).
- **Selected 3 APIs (1 per Pool — no overlap with group members):**
  - **Pool A:** `POST /api/login` (`FR-02`, `SEC-01`, `SEC-05`)
  - **Pool B:** `POST /api/apply-coupon` (`FR-09`, `SEC-02`, `SEC-05`)
  - **Pool C:** `PUT /api/admin/orders/:id/status` (`FR-18`, `FR-10`, `FR-12`, `SEC-02`, `SEC-03`)
- **Workspace Boundary:**
  - Keep all HW06 deliverables inside `deliverables/04-exercises/quoc-ky/hw_06/` (except `.github/workflows/` when adding the HW06 Newman CI workflow).
  - **NEVER** modify `backend/`, `frontend-*`, `specs/`, or other members' exercise/test folders unless explicitly instructed by the user.
  - **Zero Plagiarism (HW06 Sec 17):** Never copy test cases, scripts, prompts, or skills from other students or existing seminar test suites (`tests/postman/`, `tests/karate/`, `tests/ai-agent/`).

---

## 2. Disciplined AI-First Workflow (No Black-Box Prompting)

- **Step-by-step generation only:** Never generate all test cases for an API in a single generic prompt. Always use `.agent/skills/eshop-api-test-generator/SKILL.md` sequentially across its checkpointed steps (Step 0 Intake $\to$ Step 1 EP/BVA $\to$ Step 2 FUNC $\to$ Step 3 STATE $\to$ Step 4 SEC-01..07 $\to$ Step 5 SCHEMA $\to$ Step 6 Coverage Check $\to$ Step 7 Export):
  1. Test Basis Extraction (strictly from `specs/api_specification.md` and `specs/system_requirements_specification.md`)
  2. Domain Partitions (EP + BVA on every parameter)
  3. State Transitions (`FR-10` state machine, lockout counters, usage limits) + side-effects
  4. Security (`SEC-01..SEC-07`, BOLA/IDOR, Role Escalation, SQLi/XSS, no stack-trace leaks)
  5. Schema Validation + Headers (`Content-Type`) + Latency (`< 2000ms`)
- **Quota per API:** At least **35** AI/Skill-generated test cases AND at least **5** human-designed **Extend** test cases (especially security & state transitions) per API.
- **No Hallucinations:** Do not invent undocumented endpoints, fields, or status codes when specifying expected behavior (unless deliberately crafting negative/invalid-input cases).

---

## 3. Human-in-the-Loop Audit & Quality Standards

- **Mandatory Audit Step:** Every AI-generated test case must be reviewed and labeled `VALID`, `INVALID`, or `INCOMPLETE` with clear reasoning before execution. Raw AI output must never be submitted unreviewed.
- **Full API Test Anatomy:** Postman `pm.test(...)` scripts must verify HTTP status code, response body values, JSON Schema, headers, response time (`< 2000ms`), and system side-effects where applicable.
- **Postman Feature Coverage:** Utilize workspaces, collections/folders, variables & environments, collection pre-request/test scripts, data-driven runs (CSV/JSON), mock server, and monitor.
- **AI Critique Constraint:** `AI_Critique` must be strictly **200–300 words** and directly address AI errors/omissions, root causes, and collaboration principles learned.

---

## 4. Mandatory AI Audit Logging (`hw-ai-audit` Skill)

- **Declaration:** The AI Audit Report must explicitly include: *"I use AI tools for the following tasks,"* and declare all AI and testing tools used.
- **Logging Mechanism:** Always use the **`hw-ai-audit` skill** to record every AI interaction (Tool name, Date & Time, exact Prompt, and AI Output) consistently throughout all phases.

---

## 5. Anti-AI-Cheat & Evidence Integrity (Zero-Tolerance Rules)

- **Never Fabricate Execution Evidence:** Never forge Newman HTML reports, Postman Console outputs, test pass/fail counts, or bug screenshots. If a command or server cannot be run, report the exact blocker.
- **Mandatory `X-Student-Id` Header:** Every request in the Postman collection must inject `X-Student-Id: 23120138` via a collection-level Pre-request script with `console.log`. Evidence must be a real screenshot from Postman Console.
- **Authentic Hostname:** Newman run outputs must reflect the actual SUT host (`http://localhost:3000` or `http://127.0.0.1:3000`).
- **Self-Drawn Diagram Rule:** The AI test-generator architecture diagram (`G9.5`) must be **designed and drawn by the student** (e.g., Draw.io / Excalidraw). The agent must **NOT** generate the final submission diagram file directly.

---

## 6. Git Commit, Bug Reporting & CI/CD Discipline

- **Atomic Commits per Step:** Create separate Git commits for each stage per API (`generate`, `audit`, `extend`, `execute`, `bugs`) as well as Postman features, CI/CD runs, generator design, and final docs. Use the student's personal Git identity and never force-push or rewrite shared branch history.
- **Bug Reporting:** Report genuine SUT defects (spec vs actual behavior) in both Markdown and **GitHub Issues** on `https://github.com/faker26052005-lgtm/SUT-EShop`, attaching screenshots and marking which bugs AI missed.
- **CI/CD (GitHub Actions):** Configure a workflow running Newman against the SUT and produce **2 sample commits/runs**:
  1. All API test cases passing.
  2. Exactly 1 test case failing.

---

## 7. Submission Completeness & Agent Behavior

- **12 Required Deliverables Check:** Before final packaging (`23120138_HW06_AI_API_<SelfAssessedGrade>.zip`), verify all required files exist, including both `.md` and `.pdf` versions for Main Report, AI Critique, and AI Audit Report, Excel test matrix, Postman `.json` + Newman `.html`, CI/CD report, Bug report + issue screenshots, self-drawn diagram + pseudocode, `git-log.txt`, and `README.md`.
- **Execution Gate:** Always pause for user confirmation before advancing to the next major phase when asked, and follow explicit stop/scope instructions immediately.
