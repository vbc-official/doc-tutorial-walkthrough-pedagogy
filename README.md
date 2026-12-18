# Writing Step-by-Step Technical Tutorials That Actually Work (Viết bài hướng dẫn kỹ thuật từng bước theo phương pháp Diataxis)

> **Category / Danh mục:** Technical & Business Writing | **Repository:** `vbc-official/doc-tutorial-walkthrough-pedagogy` | **License:** MIT

- **EN:** Designs learning-focused, step-by-step technical tutorials grounded in Diataxis pedagogy so learners build a real working outcome without hitting dead ends or unexplained magic.
- **VI:** **Viết bài hướng dẫn kỹ thuật từng bước theo phương pháp Diataxis** - Thiết kế bài hướng dẫn thực hành từng bước dựa trên sư phạm Diataxis giúp người học tạo ra kết quả chạy thực tế mà không gặp ngõ cụt hay bước nhảy khó hiểu.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Writing Step-by-Step Technical Tutorials That Actually Work** (**Viết bài hướng dẫn kỹ thuật từng bước theo phương pháp Diataxis**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Writing a 'Build Your First App' tutorial, workshop lab, or developer onboarding walkthrough.
- Creating educational blog posts or documentation tutorials distinct from dry API references.
- Fixing a tutorial where learners get stuck due to skipped steps or missing context.

**Sample Prompts (EN / VI):**
- *"Use `doc-tutorial-walkthrough-pedagogy` to execute Writing Step-by-Step Technical Tutorials That Actually Work for my current project."*
- *"Áp dụng skill `doc-tutorial-walkthrough-pedagogy` (Viết bài hướng dẫn kỹ thuật từng bước theo phương pháp Diataxis) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Writing Step-by-Step Technical Tutorials That Actually Work."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Learning by doing (Diataxis): a tutorial's sole job is to guide a beginner safely to a concrete, working result - not to explain every option.
- Zero magic leaps: never skip imports, file paths, or configuration steps; show where every line of code goes.
- Frequent checkpoints: let the learner run and verify partial progress every 2-3 steps so errors surface early.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Learning Goal & Outcome** | What the learner will build and see running by the end of the tutorial. |
| **Learner Prerequisites** | Assumed baseline skills, OS/runtime versions, and required accounts or tools. |
| **Full Working Code / Steps** | Verified commands, file structure, and code snippets from start to finish. |
| **Target Duration** | Estimated completion time (e.g., 15, 30, or 45 minutes). |

**Sample JSON Payload (`input.json`):**
```json
{
  "Learning Goal & Outcome": "<What the learner will build and see running by t>",
  "Learner Prerequisites": "<Assumed baseline skills, OS/runtime versions, an>",
  "Full Working Code / Steps": "<Verified commands, file structure, and code snip>",
  "Target Duration": "<Estimated completion time (e.g., 15, 30, or 45 m>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Set Expectations and Verify Prerequisites
  - Open with 'What You Will Build' (including a screenshot or sample output) and estimated completion time.
  - List exact prerequisite versions and a single command to verify the learner's environment before Step 1.

### Step 2: Scaffold the Project Cleanly
  - Walk through creating the project directory, installing pinned or tested dependencies, and verifying the baseline runs.
  - Explain the purpose of each created file in 1 sentence.

### Step 3: Sequence Incremental Build Steps with Checkpoints
  - Break the build into 4-7 logical steps; always specify the exact filename above every code block.
  - After each major step, include a 'Verify Your Progress' command and expected output.

### Step 4: Explain the 'Why' Lightly Without Derailing
  - Give 1-2 sentences of intuition for key concepts right where they appear, and link deep theoretical dives to external reference pages.
  - Avoid showing 3 alternative ways to do the same step; pick the single cleanest path.

### Step 5: Conclude with Troubleshooting and Next Steps
  - Add a 'Common Issues' block covering the top 2-3 mistakes learners make.
  - Provide a link to the final reference repository and 2-3 logical next tutorials.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Filename-First Rule: Every code block modifying a file must be preceded by its relative path (`src/index.ts`).
- Checkpoint Cadence: Never go more than 3 consecutive steps without a runnable test or visual check.
- Single-Path Rule: Never offer 'You can use A or B' mid-tutorial; pick A and stick to it.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Showing partial code snippets ('...add this somewhere in your app...') that break when pasted.
- [!] Turning a tutorial into an exhaustive reference manual explaining every unused flag.
- [!] Using outdated package versions that fail on fresh installs.

### Verification Checklist
- [ ] Complete step-by-step tutorial with Learning Outcome, Prerequisites, Incremental Steps, Checkpoints, and Next Steps.
- [ ] Every code block labeled with its exact file path and language tag.
- [ ] Checkpoints included after major steps with expected output.
- [ ] Full walkthrough tested end-to-end on a clean environment.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/doc-tutorial-walkthrough-pedagogy.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\doc-tutorial-walkthrough-pedagogy` (Windows) or `~/.gemini/config/plugins/doc-tutorial-walkthrough-pedagogy` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/doc-tutorial-walkthrough-pedagogy/` into `.agents/skills/doc-tutorial-walkthrough-pedagogy` or `.claude/skills/doc-tutorial-walkthrough-pedagogy`.

### Repository Layout / Cấu trúc tệp
```text
doc-tutorial-walkthrough-pedagogy/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/doc-tutorial-walkthrough-pedagogy/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
