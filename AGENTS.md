<a id="townlight_procurement-agent-contract"></a>

# Townlight Procurement Agent Contract

## Source of Truth

- Upstream suite spec: `townlight/townlight/docs/CivicSuiteUnifiedSpec.md`, especially the Townlight Procurement catalog entry and suite-wide non-negotiables.
- Townlight Procurement supports RFP drafting, proposal comparison, exception extraction, scoring summaries, board memo inputs, and award-packet checklists.
- Staff own every decision.

## Hard Boundaries

- Townlight Procurement never evaluates vendors, awards contracts, submits procurements, provides legal advice, or updates a procurement system of record.
- Townlight Procurement v0.3.0 must not call live LLMs or live vendor portals.
- Proposal comparisons, exception flags, scoring summaries, and award packets must be marked staff-review-required where applicable.
- Townlight Procurement depends on Townlight Core; Townlight Core must never depend on Townlight Procurement.
- Townlight Procurement may reference Townlight Meetings, Townlight Contracts, and Townlight Records concepts only through released contracts, context IDs, or deterministic sample data in this recovery release.
- Townlight Procurement implements the ForkCommons Agent-Ready Standard v1.0 on unreleased `main` (Level 3; Windows 1.13.0.3 MSI is Level 1). Public discovery routes, Agent Access controls, and MCP are documented in `docs/AGENT-API.md`; do not overclaim Level 3 in the downloadable release.

## Verification

Run `bash scripts/verify-release.sh` before every push or release.

Run `python <forkcommons-.github>/tools/forkcommons-agent-check/agent_check.py verify-manifest install-manifest.json` when changing `install-manifest.json`, discovery routes, or Agent Access policy.

## CHECK TESTS TWICE RULE (Scott, Dec 10 2026) - every project, every agent, every time

Check every test twice before you run it, dispatch it, or build on it. Every time. No exceptions.
- Check 1: re-read the test against the code it tests. At each step: what process is running, what state exists, what happened just before (stops, restarts, in-memory vs saved state, timing, machine load).
- Check 2: confirm it another way before spending CI time, a long run, or money: a local run, a fixture test, or a written step-by-step trace.
- Only then run it. In your report, say what each check covered.
- Why: bad tests cost Scott time, usage, effort and money (Dec 10 2026: two rounds of hour-long CI exit runs failed only because of test mistakes a careful trace would have caught).
- Put this rule in every brief, handoff and prompt that you give to another agent.
