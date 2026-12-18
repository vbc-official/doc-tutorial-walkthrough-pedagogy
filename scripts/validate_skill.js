#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
