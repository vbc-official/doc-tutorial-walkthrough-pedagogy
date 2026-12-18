#!/usr/bin/env python3
"""Python runner and input validator for doc-tutorial-walkthrough-pedagogy."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "416",
  "slug": "doc-tutorial-walkthrough-pedagogy",
  "title": "Writing Step-by-Step Technical Tutorials That Actually Work",
  "description": "Designs learning-focused, step-by-step technical tutorials grounded in Diataxis pedagogy so learners build a real working outcome without hitting dead ends or unexplained magic.",
  "category": "Technical & Business Writing",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Learning Goal & Outcome",
      "detail": "What the learner will build and see running by the end of the tutorial."
    },
    {
      "field": "Learner Prerequisites",
      "detail": "Assumed baseline skills, OS/runtime versions, and required accounts or tools."
    },
    {
      "field": "Full Working Code / Steps",
      "detail": "Verified commands, file structure, and code snippets from start to finish."
    },
    {
      "field": "Target Duration",
      "detail": "Estimated completion time (e.g., 15, 30, or 45 minutes)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Set Expectations and Verify Prerequisites",
      "actions": [
        "Open with 'What You Will Build' (including a screenshot or sample output) and estimated completion time.",
        "List exact prerequisite versions and a single command to verify the learner's environment before Step 1."
      ]
    },
    {
      "stepTitle": "Scaffold the Project Cleanly",
      "actions": [
        "Walk through creating the project directory, installing pinned or tested dependencies, and verifying the baseline runs.",
        "Explain the purpose of each created file in 1 sentence."
      ]
    },
    {
      "stepTitle": "Sequence Incremental Build Steps with Checkpoints",
      "actions": [
        "Break the build into 4-7 logical steps; always specify the exact filename above every code block.",
        "After each major step, include a 'Verify Your Progress' command and expected output."
      ]
    },
    {
      "stepTitle": "Explain the 'Why' Lightly Without Derailing",
      "actions": [
        "Give 1-2 sentences of intuition for key concepts right where they appear, and link deep theoretical dives to external reference pages.",
        "Avoid showing 3 alternative ways to do the same step; pick the single cleanest path."
      ]
    },
    {
      "stepTitle": "Conclude with Troubleshooting and Next Steps",
      "actions": [
        "Add a 'Common Issues' block covering the top 2-3 mistakes learners make.",
        "Provide a link to the final reference repository and 2-3 logical next tutorials."
      ]
    }
  ],
  "rules": [
    "Filename-First Rule: Every code block modifying a file must be preceded by its relative path (`src/index.ts`).",
    "Checkpoint Cadence: Never go more than 3 consecutive steps without a runnable test or visual check.",
    "Single-Path Rule: Never offer 'You can use A or B' mid-tutorial; pick A and stick to it."
  ],
  "pitfalls": [
    "Showing partial code snippets ('...add this somewhere in your app...') that break when pasted.",
    "Turning a tutorial into an exhaustive reference manual explaining every unused flag.",
    "Using outdated package versions that fail on fresh installs."
  ],
  "checklist": [
    "Complete step-by-step tutorial with Learning Outcome, Prerequisites, Incremental Steps, Checkpoints, and Next Steps.",
    "Every code block labeled with its exact file path and language tag.",
    "Checkpoints included after major steps with expected output.",
    "Full walkthrough tested end-to-end on a clean environment."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
