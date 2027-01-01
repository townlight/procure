## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

For an existing city, make and verify a backup, close Townlight, run the signed Windows 1.13.0.3 MSI, then reopen Townlight under the same Windows account and existing profile. Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

## Earlier releases

### Windows 1.9.1.1 historical Station recorder release

Windows 1.9.1.1 improved the clerk workflows for Records, Meetings, and Code, added Open Hall icons, and fixed the ten-second Station preview.

[Release and downloads](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.9.1.1) · [Acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.1.1/ACCEPTANCE-Windows-1.9.1.1.md).

<a id="townlight_procurement-user-manual"></a>

# Townlight Procurement User Manual

## Earlier release: shared meeting imports · Windows 1.8.1.1

Windows 1.8.1.1 added shared meeting imports for 31 source families, with 34 supported source/format pairs. Installed Windows Sandbox checks exercised preview, save and durable readback using public captures and fixtures, plus the documented Townlight handoffs. These checks do not establish automatic discovery on every live portal or a complete retest of every module.

[All 31 sources, formats and handoffs](https://townlight.github.io/manuals/meeting-imports.html) · [Installed acceptance](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.8.1.1/ACCEPTANCE-Windows-1.8.1.1.md).

Windows 1.9.1.1 contained Station 0.4.4, Records 1.8.0.dev4, Townlight Runtime 0.3.3 and Meetings 1.0.6. The release acceptance summary identifies the verified workflows and the builds that produced the evidence.


## For Non-Technical Users

Townlight Procurement helps city staff keep solicitation drafts, proposal notes, exception flags, scoring summaries, staff review queues, board memo inputs, Townlight Meetings/Contracts context references, and award-packet records organized. It can draft an RFP outline, scaffold proposal comparison rows, flag common exception language, build a scoring summary, and assemble an award-packet checklist.

## In the Windows suite

Draft RFPs, compare proposals, and record an existing award decision with a linked contract draft. Install the [signed Townlight Windows beta 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and choose the profile labeled Townlight Inspections candidate (it installs all 23 modules). See the [staff operating guide](https://townlight.github.io/manuals/windows-staff-workflows.html#procurement). The package examples below describe the standalone development interface.

Current state: 0.3.1 procurement support and staff review queue runtime. Townlight Procurement can optionally save generated RFP drafts, award-packet checklists, and staff review queue records when IT configures a workpaper database. Staff-only review routes also require `TOWNLIGHT_PROCUREMENT_STAFF_API_KEY`. Townlight Procurement does not provide official vendor evaluation decisions, legal advice, live vendor portals, live LLM calls, e-procurement submission portals, award decisions, or procurement system-of-record updates. Staff own every decision.

## For IT and Technical Staff

Townlight Procurement is a FastAPI Python package pinned to `townlight-core==1.3.0.dev6`. The current runtime exposes:

- `GET /`
- `GET /health`
- `GET /townlight_procurement`
- `POST /api/v1/townlight_procurement/rfps/draft`
- `GET /api/v1/townlight_procurement/rfps/draft/{draft_id}`
- `POST /api/v1/townlight_procurement/proposals/compare`
- `POST /api/v1/townlight_procurement/proposals/exceptions`
- `POST /api/v1/townlight_procurement/scoring/summary`
- `POST /api/v1/townlight_procurement/award-packet`
- `GET /api/v1/townlight_procurement/award-packet/{packet_id}`
- `POST /api/v1/townlight_procurement/context/procurement-review`
- `POST /api/v1/townlight_procurement/integrations/mock/procurement-context`
- `POST /api/v1/townlight_procurement/staff/reviews`
- `GET /api/v1/townlight_procurement/staff/reviews`
- `PATCH /api/v1/townlight_procurement/staff/reviews/{review_id}`
- `GET /api/v1/townlight_procurement/staff/reviews/summary`

Optional persistence is controlled by `TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL`. Staff queue routes also require `TOWNLIGHT_PROCUREMENT_STAFF_API_KEY`, `X-Townlight-Procurement-Role: staff`, and `X-Townlight-Procurement-Staff-Key` matching the configured key. Townlight Procurement uses Townlight Core `staff_key_gate` for timing-safe key comparison.

Run:

```bash
python -m pip install "townlight-core @ git+https://github.com/townlight/core.git@v1.3.0.dev6"
python -m pip install -e ".[dev]"
python -m pytest -q
bash scripts/verify-release.sh
```

The Windows 1.13.0.3 MSI ships Townlight Core 1.3.0.dev4; unreleased `main` pins Townlight Core 1.3.0.dev6.

## Architecture

```mermaid
flowchart LR
  Staff["Purchasing / finance / department leads"] --> ProcurementApp["Townlight Procurement v0.3.1"]
  ProcurementApp --> Core["Townlight Core 1.3.0.dev6"]
  ProcurementApp -. released context ID .-> Meetings["Townlight Meetings 1.0.9"]
  ProcurementApp -. planned context ID .-> Contracts["Townlight Contracts 0.2.1"]
  ProcurementApp --> Queue["Staff review queue"]
  ProcurementApp --> Workpapers["RFP / award workpaper database"]
  ProcurementApp --> Export["Award packet checklist"]
```

Townlight Procurement depends on Townlight Core. Townlight Core does not depend on Townlight Procurement. Townlight Procurement v0.3.1 uses deterministic sample procurement data plus optional workpaper persistence, review-required context packets for Townlight Meetings/Contracts references, staff review queue records, and simulated integration tests for integration-depth validation.

## Agent-Ready Standard v1.0

Townlight Procurement implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md).

### For Non-Technical Users

Townlight Procurement publishes a small public discovery surface for automated assistants: `/robots.txt`, `/llms.txt`, and a read-only OpenAPI description at `/api/v1/public/openapi.json`. Public live-agent read access is on by default; AI training crawlers are off by default. This is on unreleased `main`. The Windows 1.13.0.3 MSI does not include it.

Staff can turn public-agent access on or off and set a per-minute rate limit through the authenticated Agent Access API (`/api/v1/agent/policy`). These Agent Access controls are API-only on unreleased `main` (a dedicated Agent Access UI panel or CLI is pending). Delegated agent access is off until a staff operator mints a scoped `tl_agent_...` Bearer token and enables it.

### For IT and Technical Staff

- Discovery endpoints: `GET /robots.txt`, `GET /llms.txt`, `GET /api/v1/public/openapi.json`.
- Public routes (policy and shared per-client rate limit): `GET /`, `GET /townlight_procurement`, and `POST /api/v1/townlight_procurement/proposals/compare`, `POST /api/v1/townlight_procurement/proposals/exceptions`, `POST /api/v1/townlight_procurement/scoring/summary`, `POST /api/v1/townlight_procurement/context/procurement-review`, `POST /api/v1/townlight_procurement/integrations/mock/procurement-context`.
- Persisted RFP draft and award-packet routes (agent tokens blocked; staff key required; not public and not rate-limited): `POST /api/v1/townlight_procurement/rfps/draft`, `GET /api/v1/townlight_procurement/rfps/draft/{draft_id}`, `POST /api/v1/townlight_procurement/award-packet`, `GET /api/v1/townlight_procurement/award-packet/{packet_id}`. All four require the `X-Townlight-Procurement-Staff-Key` staff key (`TOWNLIGHT_PROCUREMENT_STAFF_API_KEY`) with `X-Townlight-Procurement-Role: staff` (503 when the key is not configured, 403 when the role is missing or the key is missing/invalid). When `TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL` is configured, the POST routes persist records and create staff review queue items; without persistence the POST routes are stateless (`draft_id: null` / `packet_id: null`, `staff_review_id: null`) and the GET routes return `503`.
- Staff review queue routes (agent tokens blocked; not public and not rate-limited): `POST /api/v1/townlight_procurement/staff/reviews`, `GET /api/v1/townlight_procurement/staff/reviews`, `PATCH /api/v1/townlight_procurement/staff/reviews/{review_id}`, `GET /api/v1/townlight_procurement/staff/reviews/summary`. All four require persistence configuration and the staff key (`X-Townlight-Procurement-Staff-Key` matching `TOWNLIGHT_PROCUREMENT_STAFF_API_KEY` with `X-Townlight-Procurement-Role: staff`).
- Operator controls (human staff-key session: `X-Townlight-Procurement-Staff-Key` matching `TOWNLIGHT_PROCUREMENT_STAFF_API_KEY` with `X-Townlight-Procurement-Role: staff`; unconfigured 503, wrong role or missing/invalid key 403): `/api/v1/agent/policy`, `/api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `/api/v1/agent/audit`.
- API docs and docs assets (`/openapi.json`, `/docs`, `/redoc`, `/docs/oauth2-redirect`): agent tokens blocked.
- Delegated MCP endpoint: `POST /api/v1/agent/mcp` (JSON-RPC 2.0; default off; scoped `Authorization: Bearer tl_agent_...` tokens; tool `procurement_health`).
- Environment defaults: `TOWNLIGHT_PROCUREMENT_PUBLIC_AGENTS_ENABLED` (default true), `TOWNLIGHT_PROCUREMENT_AI_TRAINING_ALLOWED` (default false), `TOWNLIGHT_PROCUREMENT_DELEGATED_AGENTS_ENABLED` (default false), and the rate-limit environment variable documented in `docs/AGENT-API.md` (default 60 per minute).
- Behind a reverse proxy, start the app with `uvicorn --proxy-headers --forwarded-allow-ips=<gateway IP>` (never `*`) so per-client rate limits see the real client address.
- See `docs/AGENT-API.md` for the full route and policy reference, and `install-manifest.json` for the Windows 1.13.0.3 Level 1 manifest.

### Agent-Ready architecture

```mermaid
flowchart LR
  Agent["Public agent or delegated MCP agent"] --> Disc["Discovery: /robots.txt, /llms.txt, /api/v1/public/openapi.json"]
  Disc --> Public["Public routes: /, /health, /townlight_procurement, public compute POST routes"]
  Agent --> MCP["POST /api/v1/agent/mcp (scoped Bearer token, default off)"]
  Operator["Human operator (staff key)"] --> Controls["Agent Access API (policy, tokens, audit)"]
  Controls --> Sidecar["Agent Access sidecar (policy, tokens, audit log)"]
  Sidecar --> Gate["Public-agent OFF switch and shared rate limit"]
  Gate --> Public
  Sidecar --> MCP
  Public --> Core["Townlight Core 1.3.0.dev6"]
  MCP --> Core
  Controls --> Core
```

Townlight Procurement mounts the Agent-Ready middleware and discovery routes from Townlight Core 1.3.0.dev6 around its existing FastAPI routes. Public discovery and compute routes share one per-client policy gate and rate limit; persisted RFP draft/award-packet routes and staff review queue routes are blocked for agent tokens and excluded from the public policy surface (the four RFP draft and award-packet routes require the staff key with or without a database; the four staff review queue routes also require persistence configuration).

## Upgrading standalone PostgreSQL data

Stop the old service and back up its PostgreSQL database. In the same database,
verify that the old schema exists and the new schema does not. Ask the database
owner to rename the existing application schema to the new name in one
transaction, then start the upgraded service and check that existing records
are present. The operation keeps the tables and data in the same database.
SQLite files require no schema rename.


## Current source licensing

Current Townlight-owned Procurement source is Apache-2.0. Historical Apache grants and original releases retain their terms; the prior notice is preserved in the repository history folder. Third-party code retains its own license terms.
