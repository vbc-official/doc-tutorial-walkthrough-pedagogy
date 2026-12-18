#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="416"
SKILL_SLUG="doc-tutorial-walkthrough-pedagogy"
REPO_URL="https://github.com/vbc-official/doc-tutorial-walkthrough-pedagogy.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Learning Goal & Outcome" "What the learner will build and see running by the end of the tutorial."
  printf '  - %s: %s\n' "Learner Prerequisites" "Assumed baseline skills, OS/runtime versions, and required accounts or tools."
  printf '  - %s: %s\n' "Full Working Code / Steps" "Verified commands, file structure, and code snippets from start to finish."
  printf '  - %s: %s\n' "Target Duration" "Estimated completion time (e.g., 15, 30, or 45 minutes)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Complete step-by-step tutorial with Learning Outcome, Prerequisites, Incremental Steps, Checkpoints, and Next Steps."
  printf '%s\n' "2. [ ] Every code block labeled with its exact file path and language tag."
  printf '%s\n' "3. [ ] Checkpoints included after major steps with expected output."
  printf '%s\n' "4. [ ] Full walkthrough tested end-to-end on a clean environment."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
