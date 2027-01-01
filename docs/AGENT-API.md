# Townlight Procurement Agent API & Discovery Guide

Townlight Procurement implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md).

- **Tagged Windows release `townlight-windows-v1.13.0.3` (`1.13.0.3`):** Level 1. `install-manifest.json` describes the signed `Townlight-Windows-x64-1.13.0.3.msi`, its `SHA256SUMS-Windows-1.13.0.3.txt`, silent installation, headless bootstrap, and the `/health` probe. The Windows 1.13.0.3 MSI ships Townlight Procurement 0.3.1 with Townlight Core 1.3.0.dev4.
- **Unreleased `main` (Townlight Procurement 0.3.1 + Townlight Core 1.3.0.dev7):** Level 3. Adds runtime discovery endpoints (`/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), operator-managed public-agent policy and rate limits, scoped delegated Bearer tokens, the `POST /api/v1/agent/mcp` JSON-RPC endpoint, and the persisted agent audit log.

> **Operator control surface status on unreleased `main`:** The Level 3 operator controls are exposed as authenticated operator API routes (`/api/v1/agent/policy`, `/api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `/api/v1/agent/audit`) secured by the staff-key contract (`X-Townlight-Procurement-Staff-Key` matching `TOWNLIGHT_PROCUREMENT_STAFF_API_KEY` plus `X-Townlight-Procurement-Role: staff`; unconfigured staff key returns `503`, wrong role or missing/invalid staff key returns `403`). A dedicated Agent Access UI panel or CLI command is pending; the API routes are the complete control surface today.

## Default Operator Policy

| Control | Default | Environment Variable | Invalid/Typo Behavior |
| :--- | :--- | :--- | :--- |
| Public live-agent read access (`ai-input`) | **ON** (`true`) | `TOWNLIGHT_PROCUREMENT_PUBLIC_AGENTS_ENABLED` | Fails closed to `false` (warning logged) |
| AI model training crawlers (`ai-train`) | **OFF** (`false`) | `TOWNLIGHT_PROCUREMENT_AI_TRAINING_ALLOWED` | Fails closed to `false` (warning logged) |
| Delegated operator agents (Bearer + MCP) | **OFF** (`false`) | `TOWNLIGHT_PROCUREMENT_DELEGATED_AGENTS_ENABLED` | Fails closed to `false` (warning logged) |
| Public/MCP rate limit (per client IP or token/min) | `60` (`1..=600`) | `TOWNLIGHT_PROCUREMENT_AGENT_RATE_LIMIT_PER_MINUTE` | Falls back to `60` (warning logged) |
| Agent Access sidecar path | Platform default (see below) | `TOWNLIGHT_PROCUREMENT_AGENT_ACCESS_PATH` | Overrides profile/testing defaults |

The sidecar path resolves in this order: `TOWNLIGHT_PROCUREMENT_AGENT_ACCESS_PATH`, `TOWNLIGHT_PROFILE_ROOT/agent-access/townlight-procurement.json`, a per-process temporary file when `TOWNLIGHT_PROCUREMENT_TESTING=1`, `%LOCALAPPDATA%\CivicSuite\agent-access\townlight-procurement.json` on Windows, and `~/.local/state/townlight/agent-access/townlight-procurement.json` on Linux/macOS. Once the sidecar exists, it wins over environment defaults; change policy through `PUT /api/v1/agent/policy`. The directory that holds the sidecar must be writable by the service account; if the sidecar file cannot be created, the application fails to start. A corrupt sidecar is quarantined (`*.corrupt.<timestamp>`) and fails closed (`public_agents_enabled=false`, `delegated_agents_enabled=false`, `ai_training_allowed=false`).

Behind a reverse proxy, start the app with uvicorn `--proxy-headers --forwarded-allow-ips=<gateway IP>` (never `*`) so per-client rate limits use the real client address; an untrusted proxy header is ignored and all visitors share one bucket.

## Runtime Discovery Endpoints (unreleased `main`)

| Method & Path | Purpose |
| :--- | :--- |
| `GET /health` | JSON liveness probe (`{"status":"ok","service":"townlight_procurement","version":"0.3.1","townlight_core_version":"1.3.0.dev7"}`); always available |
| `GET /robots.txt` | Crawler rules with `Content-Signal` matching active policy and `Allow` before `Disallow`; always available |
| `GET /llms.txt` | Plain-Markdown overview, public routes, operator controls, and human-only gates (`403 public_agents_disabled` when off) |
| `GET /api/v1/public/openapi.json` | Filtered OpenAPI 3.1 schema containing only public GET routes, with security schemes and requirements stripped (`403` when off) |

## Public Routes (enforced by public-agent policy and rate limit)

| Method & Path | Purpose |
| :--- | :--- |
| `GET /health` | Dependency/version health JSON (exempt from the public rate limit and OFF switch) |
| `GET /` | Module status and boundaries |
| `GET /townlight_procurement` | Public procurement-support sample page (UI) |
| `POST /api/v1/townlight_procurement/proposals/compare` | Neutral proposal comparison rows for staff review (public compute route; excluded from the public OpenAPI schema because it is POST-only) |
| `POST /api/v1/townlight_procurement/proposals/exceptions` | Proposal exception flags for staff/legal review (public compute route; excluded from the public OpenAPI schema because it is POST-only) |
| `POST /api/v1/townlight_procurement/scoring/summary` | Scoring summary scaffolds without ranking vendors (public compute route; excluded from the public OpenAPI schema because it is POST-only) |
| `POST /api/v1/townlight_procurement/context/procurement-review` | Review-required procurement context with optional Townlight Meetings/Contracts IDs (public compute route; excluded from the public OpenAPI schema because it is POST-only) |
| `POST /api/v1/townlight_procurement/integrations/mock/procurement-context` | Deterministic local adversarial integration mock validation helper (public compute route; excluded from the public OpenAPI schema because it is POST-only) |

The public OpenAPI schema at `/api/v1/public/openapi.json` contains only the GET public routes (`/health`, `/`, `/townlight_procurement`); the POST-only public compute routes are documented here and in `/llms.txt` instead.

The persisted RFP draft and award-packet routes (`POST /api/v1/townlight_procurement/rfps/draft`, `GET /api/v1/townlight_procurement/rfps/draft/{draft_id}`, `POST /api/v1/townlight_procurement/award-packet`, `GET /api/v1/townlight_procurement/award-packet/{packet_id}`) and staff review queue routes (`POST /api/v1/townlight_procurement/staff/reviews`, `GET /api/v1/townlight_procurement/staff/reviews`, `PATCH /api/v1/townlight_procurement/staff/reviews/{review_id}`, `GET /api/v1/townlight_procurement/staff/reviews/summary`) are excluded from the public OpenAPI schema, the public routes list in `/llms.txt`, `/robots.txt` allow rules, the public-agent OFF switch, and the public rate limit. All eight require the `X-Townlight-Procurement-Staff-Key` staff key (`TOWNLIGHT_PROCUREMENT_STAFF_API_KEY`) with `X-Townlight-Procurement-Role: staff` (503 when the key is not configured, 403 when the role is missing or the key is missing/invalid); the four staff review queue routes also require persistence configuration. When `TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL` is configured, the RFP draft and award-packet POST routes persist records and create staff review queue items (stateless with `draft_id`/`packet_id`/`staff_review_id` `null` otherwise, and the GET routes return `503` without persistence). Agent tokens are blocked on all eight routes.

All public routes and discovery share one per-client sliding-window rate limit (`TOWNLIGHT_PROCUREMENT_AGENT_RATE_LIMIT_PER_MINUTE`, default `60` per minute) across `/llms.txt`, `/api/v1/public/openapi.json`, `/`, `/townlight_procurement`, and the five public procurement compute POST routes. Exceeding it returns HTTP `429 Too Many Requests` with a `Retry-After` header and `{"error":{"code":"public_rate_limited",...}}`. `/health` and `/robots.txt` are exempt from the public rate limit. The public rate limit is enforced per process in memory; with N server workers, a client can receive up to N times the configured limit.

Turning public agent access off (`public_agents_enabled=false`) returns HTTP `403` with `{"error":{"code":"public_agents_disabled",...}}` on `/`, `/townlight_procurement`, the five public procurement compute POST routes, `/llms.txt`, and `/api/v1/public/openapi.json`. Because those are shared public routes, this also blocks human visitors on them until public access is turned back on; `/health`, `/robots.txt`, the persisted RFP draft and award-packet routes, and the staff review queue routes remain available to authenticated staff presenting the configured staff key.

## Level 3 Delegated Agent Access (Operator-Controlled, Default Off)

1. An authenticated human operator enables delegated access with `PUT /api/v1/agent/policy` (`{"delegated_agents_enabled": true}`).
2. The operator mints a scoped token with `POST /api/v1/agent/tokens` (`{"name": "...", "scopes": ["read"]}`, optional `ttl_seconds`). The plaintext `tl_agent_<id>.<secret>` token is returned once; only its SHA-256 hash is persisted.
3. The agent calls `POST /api/v1/agent/mcp` with `Authorization: Bearer tl_agent_...` using JSON-RPC 2.0 (`initialize`, `notifications/initialized`, `ping`, `tools/list`, `tools/call`).

Available MCP tools (all require the `read` scope):

| Tool | Description |
| :--- | :--- |
| `procurement_health` | Return Townlight Procurement health status and version. |

Every authenticated MCP call is recorded in the bounded persisted audit log (`GET /api/v1/agent/audit`) with `token_id`, `token_name`, `method`, `path_or_tool`, `outcome`, and `status_code`. `ping` calls update in-memory counters only and never evict tool-read audit entries. Revoking a token with `DELETE /api/v1/agent/tokens/{id}` immediately rejects further calls with `401 agent_token_revoked`.

## Human-Only Gates

The following routes are blocked for delegated `tl_agent_...` Bearer tokens with `403` (`This operation requires a human operator session.`), even when delegated access is enabled:

- Persisted RFP draft and award-packet routes (`POST /api/v1/townlight_procurement/rfps/draft`, `GET /api/v1/townlight_procurement/rfps/draft/{draft_id}`, `POST /api/v1/townlight_procurement/award-packet`, `GET /api/v1/townlight_procurement/award-packet/{packet_id}`): agent tokens are blocked on all four. All four require the `X-Townlight-Procurement-Staff-Key` staff key (`TOWNLIGHT_PROCUREMENT_STAFF_API_KEY`) with `X-Townlight-Procurement-Role: staff` (503 when the key is not configured, 403 when the role is missing or the key is missing/invalid). When `TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL` is configured the POST routes persist records and create staff review queue items; without persistence the POST routes are stateless (`draft_id: null` / `packet_id: null`, `staff_review_id: null`) and the GET routes return `503`.
- Staff review queue routes (`POST /api/v1/townlight_procurement/staff/reviews`, `GET /api/v1/townlight_procurement/staff/reviews`, `PATCH /api/v1/townlight_procurement/staff/reviews/{review_id}`, `GET /api/v1/townlight_procurement/staff/reviews/summary`): agent tokens are blocked on all four. All four require persistence configuration and the `X-Townlight-Procurement-Staff-Key` staff key (`TOWNLIGHT_PROCUREMENT_STAFF_API_KEY`) with `X-Townlight-Procurement-Role: staff`.
- Agent Access policy, token, and audit administration (`/api/v1/agent/policy`, `/api/v1/agent/tokens`, `/api/v1/agent/audit`); requires the `X-Townlight-Procurement-Staff-Key` staff key (`TOWNLIGHT_PROCUREMENT_STAFF_API_KEY`) with `X-Townlight-Procurement-Role: staff`
- API docs (`/openapi.json`, `/docs`, `/redoc`, `/docs/oauth2-redirect`); agent tokens blocked

Discovery/health paths (`/health`, `/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), public routes (`/`, `/townlight_procurement`, and the five public procurement compute POST routes), and the MCP endpoint `/api/v1/agent/mcp` remain reachable with an agent Bearer token.

## Verifying Locally

```bash
python <forkcommons-.github>/tools/forkcommons-agent-check/agent_check.py verify-manifest install-manifest.json
python <forkcommons-.github>/tools/forkcommons-agent-check/agent_check.py verify-live http://127.0.0.1:8000 --require-level 2 --public-openapi-path /api/v1/public/openapi.json
```

On Git Bash for Windows, prefix the `verify-live` command with `MSYS_NO_PATHCONV=1` so the `/api/v1/public/openapi.json` path is not rewritten.
