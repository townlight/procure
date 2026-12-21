## Windows 1.13.0.1 current release

Townlight for Windows 1.13.0.1 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.1) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.1/ACCEPTANCE-Windows-1.13.0.1.md).

Windows 1.13.0.1 moves the suite to Townlight Core 1.3.0.dev4, which adds SharePoint and Microsoft 365 mail source types and a catalog import that does not depend on database collation. It ships Townlight Records 1.8.3, Townlight Meetings 1.0.9 and Townlight Code 1.0.11. All other modules are re-pinned to Core 1.3.0.dev4 with no version change. The Utilities, Library and Elections workflows are the same as in 1.12.0.1.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.1](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.1).

For an existing city, make and verify a backup, close Townlight, run the signed Windows 1.13.0.1 MSI, then reopen Townlight under the same Windows account and existing profile. Townlight for Windows 1.13.0.1 was tested on the exact signed installer: a fresh installation and upgrades from 1.10.0.1, 1.11.0.1 and 1.12.0.1 passed, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

## Earlier releases

### Windows 1.9.1.1 historical Station recorder release

Windows 1.9.1.1 improved the clerk workflows for Records, Meetings, and Code, added Open Hall icons, and fixed the ten-second Station preview.

[Release and downloads](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.9.1.1) · [Acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.1.1/ACCEPTANCE-Windows-1.9.1.1.md).

<a id="townlight_procurement-user-manual"></a>

# Townlight Procurement User Manual

## Shared meeting imports · Windows 1.8.1.1

Windows 1.8.1.1 added shared meeting imports for 31 source families, with 34 supported source/format pairs. Installed Windows Sandbox checks exercised preview, save and durable readback using public captures and fixtures, plus the documented Townlight handoffs. These checks do not establish automatic discovery on every live portal or a complete retest of every module.

[All 31 sources, formats and handoffs](https://townlight.github.io/manuals/meeting-imports.html) · [Installed acceptance](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.8.1.1/ACCEPTANCE-Windows-1.8.1.1.md).

Windows 1.9.1.1 contained Station 0.4.4, Records 1.8.0.dev4, Townlight Runtime 0.3.3 and Meetings 1.0.6. The release acceptance summary identifies the verified workflows and the builds that produced the evidence.


## For Non-Technical Users

Townlight Procurement helps city staff keep solicitation drafts, proposal notes, exception flags, scoring summaries, staff review queues, board memo inputs, Townlight Meetings/Contracts context references, and award-packet records organized. It can draft an RFP outline, scaffold proposal comparison rows, flag common exception language, build a scoring summary, and assemble an award-packet checklist.

## In the Windows suite

Draft RFPs, compare proposals, and record an existing award decision with a linked contract draft. Install the [signed Townlight Windows beta 1.13.0.1](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.1) and select the full profile. See the [staff operating guide](https://townlight.github.io/manuals/windows-staff-workflows.html#procurement). The package examples below describe the standalone development interface.

Current state: 0.3.1 procurement support and staff review queue runtime. Townlight Procurement can optionally save generated RFP drafts, award-packet checklists, and staff review queue records when IT configures a workpaper database. Staff-only review routes also require `TOWNLIGHT_PROCUREMENT_STAFF_API_KEY`. Townlight Procurement does not provide official vendor evaluation decisions, legal advice, live vendor portals, live LLM calls, e-procurement submission portals, award decisions, or procurement system-of-record updates. Staff own every decision.

## For IT and Technical Staff

Townlight Procurement is a FastAPI Python package pinned to the published `townlight-core==1.3.0.dev4` release wheel. The current runtime exposes:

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
python -m pip install git+https://github.com/townlight/core.git@v1.3.0.dev4
python -m pip install -e ".[dev]"
python -m pytest -q
bash scripts/verify-release.sh
```

## Architecture

```mermaid
flowchart LR
  Staff["Purchasing / finance / department leads"] --> Townlight Procurement["Townlight Procurement v0.3.1"]
  Townlight Procurement --> CivicCore["Townlight Core 1.3.0.dev4"]
  Townlight Procurement -. released context ID .-> CivicClerk["CivicClerk v1.0.0"]
  Townlight Procurement -. future context ID .-> CivicContracts["CivicContracts"]
  Townlight Procurement --> Queue["Staff review queue"]
  Townlight Procurement --> Workpapers["RFP / award workpaper database"]
  Townlight Procurement --> Export["Award packet checklist"]
```

Townlight Procurement depends on Townlight Core. Townlight Core does not depend on Townlight Procurement. Townlight Procurement v0.3.1 uses deterministic sample procurement data plus optional staff-gated persistence, review-required context packets for Townlight Meetings/Contracts references, staff review queue records, and adversarial local mocks for integration-depth validation.

## Upgrading standalone PostgreSQL data

Stop the old service and back up its PostgreSQL database. In the same database,
verify that the old schema exists and the new schema does not. As the schema
owner, run the following in a transaction, then start the upgraded service
and check that existing records are present. The operation keeps the tables
and data in the same database. SQLite files require no schema rename.

```sql
BEGIN;
ALTER SCHEMA civicprocure RENAME TO townlight_procurement;
COMMIT;
```

## Current source licensing

Current Townlight-owned Procurement source is Apache-2.0. Historical Apache grants and original releases retain their terms; the prior notice is preserved in `docs/history/licensing/Apache-2.0-original.txt`. This source correction does not relicense third-party code or replace the released Windows 1.8.1.1 artifacts.
