# Changelog

## [Unreleased]

### Added

- ForkCommons Agent-Ready Standard v1.0 on unreleased `main` (Level 3): runtime discovery (`/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), operator-managed public-agent policy and shared public rate limit, scoped delegated Bearer tokens, `POST /api/v1/agent/mcp` with the `procurement_health` tool, and the persisted agent audit log.
- `install-manifest.json` (Windows 1.13.0.3 Level 1 manifest), `docs/AGENT-API.md`, and `docs/llms.txt`.
- Regression tests for discovery, OFF switch, rate limits, MCP lifecycle/audit/revocation, human-only gates, persistence isolation, operator auth, and path-normalization hardening (`%0A` and trailing-slash `root_path`).

### Changed

- Pinned Townlight Core to `1.3.0.dev6` (the Windows 1.13.0.3 MSI still ships Townlight Core 1.3.0.dev4) and raised the FastAPI floor to `>=0.135.0,<1.0.0`.
- Updated README, user manual, landing page, and CI with the Agent-Ready section, and a SHA-pinned manifest verification job.
- Closed pre-existing repository debt: the four persisted RFP draft and award-packet routes now require the `X-Townlight-Procurement-Staff-Key` staff key (`TOWNLIGHT_PROCUREMENT_STAFF_API_KEY`) with `X-Townlight-Procurement-Role: staff` (503 when unconfigured, 403 when missing or wrong), and remaining GitHub Actions are pinned to commit SHAs.

## 0.3.1 - Windows maintenance

License note: versions already released keep the license they shipped with (AGPL-3.0-only); new versions are Apache-2.0 for code and CC BY 4.0 for documents.

Include current staff authorization and package metadata corrections in the Windows maintenance composition.

## 0.3.0

- Renamed the distribution to `townlight-procurement` and the import package to `townlight_procurement`.
- Aligned with the Townlight Core version used by the Windows suite.


## [0.2.0] - 2026-05-11

### Changed

- feat(deps): bump civiccore pin to v1.1.0 and use shared `staff_key_gate` for timing-safe staff review queue auth.

## [0.2.0] - 2026-05-10

- Demoted the false v1.0.0 release label after the external CivicSuite audit found this module is a recovery/foundation module, not a canonical spec-complete v1 product.
- Preserved the useful recovery work while resetting the public package version to 0.2.0.
- Kept the CivicCore v1.0.0 wheel dependency and pinned it with SHA256 for release integrity.
- Supersedes the prior public v1.0.0 posture; do not treat v1.0.0 as production-ready or spec-complete.

All notable changes to CivicProcure will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] - 2026-05-09

### Added

- CivicCore v1.0.0 release-wheel alignment.
- Staff-only procurement review queue workflows protected by `CIVICPROCURE_STAFF_API_KEY`.
- Review-required CivicClerk/CivicContracts procurement context endpoint.
- Adversarial local integration mocks for spoofed roles, official evaluation attempts, award-decision attempts, procurement submission attempts, legal-advice claims, stale context, and live vendor-portal claims.
- v1.0.0 docs, tests, browser QA evidence, release verification, and installer-integration requirement tracking.

### Changed

- Public UI and runtime health/version surfaces now report the CivicProcure v0.2.0 productization lane.

## [0.1.1] - 2026-04-28

### Changed

- Aligned CivicProcure to `civiccore==0.3.0`.
- Updated current-facing docs, release gate, CI wheel install, health/version tests, and browser QA evidence for the v0.1.1 compatibility release.
- Added optional SQLAlchemy-backed RFP draft and award-packet workpaper persistence behind `CIVICPROCURE_WORKPAPER_DB_URL`, with retrieval endpoints and actionable setup errors.

## [0.1.0] - 2026-04-27

### Added

- FastAPI package/runtime foundation pinned to `civiccore==0.2.0`.
- RFP drafting helper using deterministic sample data.
- proposal comparison helper with staff-verification boundary.
- exception extraction helper with review-required boundary.
- scoring summary helper.
- Award-packet checklist for procurement records.
- Accessible public sample UI at `/civicprocure` with browser QA coverage.
- Release gate: tests, docs, placeholder import guard, Ruff, and build artifact checks.

### Not Shipped

- live vendor portals, official vendor evaluation decisions, legal advice, live LLM calls, e-procurement submission portals, and procurement system-of-record integrations.
