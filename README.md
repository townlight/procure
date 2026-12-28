Townlight Procurement, in the Townlight for Windows public beta, helps town staff handle RFP workpapers, proposal summaries, scoring, award decisions and contract drafts. [A Fork Commons project](https://forkcommons.org/townlight.html#shipping-now).

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

For an existing city, make and verify a backup, close Townlight, run the signed Windows 1.13.0.3 MSI, then reopen Townlight under the same Windows account and existing profile. Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

## Earlier releases

### Windows 1.9.1.1 historical Station recorder release

Windows 1.9.1.1 improved the clerk workflows for Records, Meetings, and Code, added Open Hall icons, and fixed the ten-second Station preview.

[Release and downloads](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.9.1.1) · [Acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.1.1/ACCEPTANCE-Windows-1.9.1.1.md).

<a id="townlight_procurement"></a>

# Townlight Procurement

## Earlier release: shared meeting imports · Windows 1.8.1.1

Windows 1.8.1.1 added shared meeting imports for 31 source families, with 34 supported source/format pairs. Installed Windows Sandbox checks exercised preview, save and durable readback using public captures and fixtures, plus the documented Townlight handoffs. These checks do not establish automatic discovery on every live portal or a complete retest of every module.

[All 31 sources, formats and handoffs](https://townlight.github.io/manuals/meeting-imports.html) · [Installed acceptance](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.8.1.1/ACCEPTANCE-Windows-1.8.1.1.md).

Windows 1.9.1.1 contained Station 0.4.4, Records 1.8.0.dev4, Townlight Runtime 0.3.3 and Meetings 1.0.6. The release acceptance summary identifies the verified workflows and the builds that produced the evidence.


Townlight Procurement is the Townlight module for procurement RFP drafting, proposal comparison, exception extraction, scoring summaries, board memo inputs, staff review queues, review-required Townlight Meetings/Contracts context packets, simulated integration tests, and award-packet checklists.

## In the Windows suite

Draft RFPs, compare proposals, and record an existing award decision with a linked contract draft. Install the [signed Townlight Windows beta 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and choose the profile labeled Townlight Inspections candidate (it installs all 23 modules). See the [staff operating guide](https://townlight.github.io/manuals/windows-staff-workflows.html#procurement). The package examples below describe the standalone development interface.

Current state: **v0.3.1 procurement support and staff review queue runtime**. This repo ships a FastAPI package aligned to the Townlight Core 1.3.0.dev4, health/root endpoints, documentation gates, deterministic and database-backed RFP drafting, award-packet workpapers, staff-only review queue workflows, review-required Townlight Meetings/Contracts procurement context packets, simulated integration tests, proposal comparison scaffolds, exception extraction, scoring summary helper, award-packet checklist, and accessible public sample UI at `/townlight_procurement`. It does **not** ship live vendor portals, official vendor evaluation decisions, legal advice, live LLM calls, e-procurement submission portals, award decisions, or procurement system-of-record integrations.

<a id="what-townlight_procurement-does"></a>

## What Townlight Procurement Does

- Draft sample RFP outlines and recommend a staff owner.
- Scaffold neutral proposal comparison rows for staff review.
- Flag common proposal exception language for staff/legal review.
- Build scoring summary scaffolds without ranking vendors.
- Produce award-packet checklists for procurement records.
- Persist RFP drafts and award-packet workpapers when `TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL` is configured.
- Route procurement review work through staff-only queue endpoints protected by `TOWNLIGHT_PROCUREMENT_STAFF_API_KEY`.
- Carry Townlight Meetings, Townlight Contracts, and solicitation context IDs into review-required packets without calling those systems live.
- Validate simulated integration tests for spoofed roles, official evaluation attempts, award-decision attempts, submission attempts, legal-advice claims, stale context, and live vendor-portal claims.
- Demonstrate a public procurement-support UI at `/townlight_procurement`.

<a id="what-townlight_procurement-does-not-do"></a>

## What Townlight Procurement Does Not Do

- It does not evaluate vendors.
- It does not award contracts or make award decisions.
- It does not submit procurements.
- It does not provide legal advice.
- It does not call live LLMs or live vendor portals in Townlight for Windows 1.13.0.3.
- It does not replace a procurement system of record.

<a id="civiccore-dependency"></a>

## Townlight Core Dependency

Townlight Procurement installs against `townlight-core==1.3.0.dev4`:

```bash
python -m pip install "townlight-core @ git+https://github.com/townlight/core.git@v1.3.0.dev4"
```

## API Surface

- `GET /` returns the shipped/planned boundary.
- `GET /health` returns package and Townlight Core versions.
- `GET /townlight_procurement` returns the accessible public sample UI.
- `POST /api/v1/townlight_procurement/rfps/draft` returns sample RFP drafting and a `staff_review_id` when persistence is configured.
- `GET /api/v1/townlight_procurement/rfps/draft/{draft_id}` retrieves a persisted RFP draft when workpaper persistence is configured.
- `POST /api/v1/townlight_procurement/proposals/compare` returns proposal comparison rows.
- `POST /api/v1/townlight_procurement/proposals/exceptions` returns exception flags.
- `POST /api/v1/townlight_procurement/scoring/summary` returns scoring-summary sections.
- `POST /api/v1/townlight_procurement/award-packet` returns an award-packet checklist and a `staff_review_id` when persistence is configured.
- `GET /api/v1/townlight_procurement/award-packet/{packet_id}` retrieves a persisted award-packet checklist when workpaper persistence is configured.
- `POST /api/v1/townlight_procurement/context/procurement-review` returns review-required procurement context with optional Townlight Meetings/Contracts IDs.
- `POST /api/v1/townlight_procurement/integrations/mock/procurement-context` validates local adversarial integration payloads.
- `POST /api/v1/townlight_procurement/staff/reviews` creates a staff-only review queue item.
- `GET /api/v1/townlight_procurement/staff/reviews` lists staff-only review queue items.
- `PATCH /api/v1/townlight_procurement/staff/reviews/{review_id}` updates staff-only queue status, assignment, and resolution.
- `GET /api/v1/townlight_procurement/staff/reviews/summary` returns staff queue counts.

## Optional Workpaper Persistence And Staff Queue

Set `TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL` to a SQLAlchemy database URL to store generated RFP drafts, award-packet checklists, and staff review queue records:

```bash
export TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL="sqlite+pysqlite:///./townlight_procurement.db"
```

Set `TOWNLIGHT_PROCUREMENT_STAFF_API_KEY` before using staff-only review routes:

```bash
export TOWNLIGHT_PROCUREMENT_STAFF_API_KEY="replace-with-city-secret"
```

Staff routes require `X-Townlight-Procurement-Role: staff` and `X-Townlight-Procurement-Staff-Key` matching the configured key. Townlight Procurement uses Townlight Core `staff_key_gate` for timing-safe key comparison. Without persistence, Townlight Procurement remains deterministic and stateless. Retrieval and staff-only endpoints return actionable `503` responses that name the required configuration.

## Local Development

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
bash scripts/verify-release.sh
```

## License

Current Townlight-owned code is Apache-2.0. Documentation is CC BY 4.0.

## Current source licensing

Current Townlight-owned Procurement source is Apache-2.0. Historical Apache grants and original releases retain their terms; the prior notice is preserved in the repository history folder. Third-party code retains its own license terms.

## Historical version tags

The retained `v1.0.0` tag is a superseded earlier source tag, not the current Procurement package or a current Windows release. Its numeric ordering must not be used to choose the installed version. The current Windows bundle contains `townlight-procurement` 0.3.1; use the [published Suite version and exact component source pins](https://townlight.github.io/versions.html). The historical tag and original release artifacts remain unchanged. GitHub has no separate `v1.0.0` release page for this repository.
