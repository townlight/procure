#!/usr/bin/env bash
set -euo pipefail

required=(
  "README.md"
  "README.txt"
  "CHANGELOG.md"
  "CONTRIBUTING.md"
  "LICENSE"
  "LICENSE-CODE"
  "LICENSE-DOCS"
  ".gitignore"
  "AGENTS.md"
  "USER-MANUAL.md"
  "SECURITY.md"
  "SUPPORT.md"
  "CODE_OF_CONDUCT.md"
  ".github/PULL_REQUEST_TEMPLATE.md"
  ".github/ISSUE_TEMPLATE/bug_report.md"
  ".github/ISSUE_TEMPLATE/feature_request.md"
  ".github/ISSUE_TEMPLATE/config.yml"
  "docs/RECONCILIATION.md"
  "docs/MILESTONES.md"
  "docs/IMPLEMENTATION_PLAN.md"
  "docs/github-discussions-seed.md"
  "MILESTONE_0_7_DONE.md"
  "docs/index.html"
  "pyproject.toml"
  "townlight_procurement/__init__.py"
  "townlight_procurement/main.py"
  "townlight_procurement/rfp_draft.py"
  "townlight_procurement/proposal_compare.py"
  "townlight_procurement/exception_extract.py"
  "townlight_procurement/scoring_summary.py"
  "townlight_procurement/award_packet.py"
  "townlight_procurement/integration_mocks.py"
  "townlight_procurement/persistence.py"
  "townlight_procurement/public_ui.py"
  "install-manifest.json"
  "docs/AGENT-API.md"
  "docs/llms.txt"
  "townlight_procurement/agent_ready.py"
  "tests/test_agent_ready.py"
)

echo "==> Required-artifact check"
for file in "${required[@]}"; do
  if [[ ! -f "$file" ]]; then
    echo "FAIL: missing required artifact: $file" >&2
    exit 1
  fi
done

echo "==> Current-facing shipped/planned truth check"
current_files=("README.md" "README.txt" "USER-MANUAL.md" "docs/index.html")
bad_markers=(
  "official vendor evaluation decisions are available"
  "legal advice is available"
  "live vendor portals are available"
  "live LLM calls are available"
  "e-procurement submission portals are available"
  "award decisions are available"
  "system-of-record integrations are available"
  "production staff-review queues are available"
)

for file in "${current_files[@]}"; do
  for marker in "${bad_markers[@]}"; do
    if grep -Fqi "$marker" "$file"; then
      echo "FAIL: stale/planned-as-shipped marker '$marker' found in $file" >&2
      exit 1
    fi
  done
done

echo "==> Manual structure check"
for file in README.md README.txt USER-MANUAL.md USER-MANUAL.txt; do
  if ! grep -Fq "Windows 1.13.0.3 current release" "$file"; then
    echo "VERIFY-DOCS: missing current release header in $file"
    exit 1
  fi
  if ! grep -Fq "Agent-Ready Standard v1.0" "$file"; then
    echo "VERIFY-DOCS: missing Agent-Ready Standard v1.0 section in $file"
    exit 1
  fi
  if ! grep -Fq "Townlight Procurement implements the" "$file"; then
    echo "VERIFY-DOCS: missing Agent-Ready Standard v1.0 body sentence in $file"
    exit 1
  fi
  if ! grep -Fq "ForkCommons Agent-Ready Standard v1.0" "$file"; then
    echo "VERIFY-DOCS: missing ForkCommons Agent-Ready Standard v1.0 reference in $file"
    exit 1
  fi
done

for file in README.md USER-MANUAL.md; do
  if ! grep -Fq "## Agent-Ready Standard v1.0" "$file"; then
    echo "VERIFY-DOCS: missing Agent-Ready Standard v1.0 heading in $file"
    exit 1
  fi
done

for file in README.md README.txt; do
  api_line=$(grep -n -E "^(## )?Optional Workpaper Persistence And Staff Queue$" "$file" | head -n 1 | cut -d: -f1 || true)
  agent_line=$(grep -n -E "^(## )?Agent-Ready Standard v1.0$" "$file" | head -n 1 | cut -d: -f1 || true)
  local_line=$(grep -n -E "^(## )?Local Development$" "$file" | head -n 1 | cut -d: -f1 || true)
  if [[ -z "$api_line" || -z "$agent_line" || -z "$local_line" || "$agent_line" -le "$api_line" || "$agent_line" -ge "$local_line" ]]; then
    echo "VERIFY-DOCS: Agent-Ready section must sit between Optional Workpaper Persistence And Staff Queue and Local Development in $file"
    exit 1
  fi
done

for file in USER-MANUAL.md USER-MANUAL.txt; do
  arch_line=$(grep -n -E "^(## )?Architecture$" "$file" | head -n 1 | cut -d: -f1 || true)
  agent_line=$(grep -n -E "^(## )?Agent-Ready Standard v1.0$" "$file" | head -n 1 | cut -d: -f1 || true)
  next_line=$(grep -n -E "^(## )?Upgrading standalone PostgreSQL data$" "$file" | head -n 1 | cut -d: -f1 || true)
  if [[ -z "$arch_line" || -z "$agent_line" || -z "$next_line" || "$agent_line" -le "$arch_line" || "$agent_line" -ge "$next_line" ]]; then
    echo "VERIFY-DOCS: Agent-Ready section must sit between Architecture and Upgrading standalone PostgreSQL data in $file"
    exit 1
  fi
done

echo "VERIFY-DOCS: PASSED"
