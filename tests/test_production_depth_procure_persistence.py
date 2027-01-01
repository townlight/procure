from __future__ import annotations

from pathlib import Path

from fastapi.testclient import TestClient

from townlight_procurement.main import _dispose_workpaper_repository, app
from townlight_procurement.persistence import ProcureWorkpaperRepository

client = TestClient(app)


def test_repository_persists_rfp_and_award_packet(tmp_path: Path) -> None:
    db_path = tmp_path / "townlight_procurement.db"
    repo = ProcureWorkpaperRepository(db_url=f"sqlite+pysqlite:///{db_path.as_posix()}")
    rfp = repo.create_rfp_draft(
        procurement_title="Bridge design RFP",
        procurement_type="professional services",
        city_need="Bridge inspection and design support.",
    )
    packet = repo.create_award_packet(
        solicitation_id="rfp-2026-001",
        title="Bridge design award",
        format="markdown",
    )
    repo.engine.dispose()

    reloaded = ProcureWorkpaperRepository(db_url=f"sqlite+pysqlite:///{db_path.as_posix()}")
    assert reloaded.get_rfp_draft(rfp.draft_id).recommended_owner == (
        "Department lead + Legal + Purchasing"
    )
    assert reloaded.get_award_packet(packet.packet_id).solicitation_id == "rfp-2026-001"
    reloaded.engine.dispose()
    db_path.unlink()


def test_procure_persistence_api_round_trip(monkeypatch, tmp_path: Path) -> None:
    db_path = tmp_path / "townlight_procurement-api.db"
    monkeypatch.setenv(
        "TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL", f"sqlite+pysqlite:///{db_path.as_posix()}"
    )
    monkeypatch.setenv("TOWNLIGHT_PROCUREMENT_STAFF_API_KEY", "test-staff-key")
    _dispose_workpaper_repository()
    headers = {
        "X-Townlight-Procurement-Role": "staff",
        "X-Townlight-Procurement-Staff-Key": "test-staff-key",
    }
    rfp = client.post(
        "/api/v1/townlight_procurement/rfps/draft",
        headers=headers,
        json={
            "procurement_title": "Bridge design RFP",
            "procurement_type": "professional services",
            "city_need": "Bridge inspection and design support.",
        },
    )
    fetched_rfp = client.get(
        f"/api/v1/townlight_procurement/rfps/draft/{rfp.json()['draft_id']}", headers=headers
    )
    packet = client.post(
        "/api/v1/townlight_procurement/award-packet",
        headers=headers,
        json={"title": "Bridge design award", "solicitation_id": "rfp-2026-001"},
    )
    fetched_packet = client.get(
        f"/api/v1/townlight_procurement/award-packet/{packet.json()['packet_id']}",
        headers=headers,
    )
    _dispose_workpaper_repository()
    monkeypatch.delenv("TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL")
    monkeypatch.delenv("TOWNLIGHT_PROCUREMENT_STAFF_API_KEY")

    assert fetched_rfp.status_code == 200
    assert fetched_rfp.json()["recommended_owner"] == "Department lead + Legal + Purchasing"
    assert fetched_packet.status_code == 200
    assert fetched_packet.json()["solicitation_id"] == "rfp-2026-001"
    db_path.unlink()


def test_rfp_and_award_persistence_create_staff_review_queue(monkeypatch, tmp_path: Path) -> None:
    db_path = tmp_path / "townlight_procurement-staff-review.db"
    monkeypatch.setenv(
        "TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL", f"sqlite+pysqlite:///{db_path.as_posix()}"
    )
    monkeypatch.setenv("TOWNLIGHT_PROCUREMENT_STAFF_API_KEY", "test-staff-key")
    _dispose_workpaper_repository()

    headers = {"X-Townlight-Procurement-Role": "staff", "X-Townlight-Procurement-Staff-Key": "test-staff-key"}
    rfp = client.post(
        "/api/v1/townlight_procurement/rfps/draft",
        headers=headers,
        json={
            "procurement_title": "Bridge design RFP",
            "procurement_type": "professional services",
            "city_need": "Bridge inspection and design support.",
        },
    )
    packet = client.post(
        "/api/v1/townlight_procurement/award-packet",
        headers=headers,
        json={"title": "Bridge design award", "solicitation_id": "rfp-2026-001"},
    )
    queue_response = client.get("/api/v1/townlight_procurement/staff/reviews", headers=headers)
    summary_response = client.get("/api/v1/townlight_procurement/staff/reviews/summary", headers=headers)

    _dispose_workpaper_repository()
    monkeypatch.delenv("TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL")
    monkeypatch.delenv("TOWNLIGHT_PROCUREMENT_STAFF_API_KEY")

    assert rfp.status_code == 200
    assert rfp.json()["staff_review_id"]
    assert packet.status_code == 200
    assert packet.json()["staff_review_id"]
    assert queue_response.status_code == 200
    items = queue_response.json()["items"]
    assert len(items) == 2
    assert {item["review_id"] for item in items} == {
        rfp.json()["staff_review_id"],
        packet.json()["staff_review_id"],
    }
    assert summary_response.status_code == 200
    assert summary_response.json()["open_items"] == 2
    db_path.unlink()


def test_staff_review_queue_lifecycle_is_staff_gated_and_persistent(monkeypatch, tmp_path: Path) -> None:
    db_path = tmp_path / "townlight_procurement-staff-review-lifecycle.db"
    monkeypatch.setenv(
        "TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL", f"sqlite+pysqlite:///{db_path.as_posix()}"
    )
    monkeypatch.setenv("TOWNLIGHT_PROCUREMENT_STAFF_API_KEY", "test-staff-key")
    _dispose_workpaper_repository()

    headers = {"X-Townlight-Procurement-Role": "staff", "X-Townlight-Procurement-Staff-Key": "test-staff-key"}
    blocked = client.post(
        "/api/v1/townlight_procurement/staff/reviews",
        json={
            "solicitation_id": "rfp-2026-002",
            "procurement_title": "Street sweeper RFP",
            "reason": "Exceptions require review.",
        },
    )
    created = client.post(
        "/api/v1/townlight_procurement/staff/reviews",
        headers=headers,
        json={
            "solicitation_id": "rfp-2026-002",
            "procurement_title": "Street sweeper RFP",
            "reason": "Exceptions require review.",
        },
    )
    review_id = created.json()["review_id"]
    invalid_update = client.patch(
        f"/api/v1/townlight_procurement/staff/reviews/{review_id}",
        headers=headers,
        json={"status": "resolved"},
    )
    resolved = client.patch(
        f"/api/v1/townlight_procurement/staff/reviews/{review_id}",
        headers=headers,
        json={"status": "resolved", "assigned_to": "purchasing", "resolution": "Reviewed."},
    )

    _dispose_workpaper_repository()
    reloaded = client.get("/api/v1/townlight_procurement/staff/reviews?status=resolved", headers=headers)

    _dispose_workpaper_repository()
    monkeypatch.delenv("TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL")
    monkeypatch.delenv("TOWNLIGHT_PROCUREMENT_STAFF_API_KEY")

    assert blocked.status_code == 403
    assert "X-Townlight-Procurement-Role" in blocked.json()["detail"]["fix"]
    assert created.status_code == 200
    assert created.json()["status"] == "open"
    assert invalid_update.status_code == 422
    assert "resolution is required" in invalid_update.json()["detail"]["fix"]
    assert resolved.status_code == 200
    assert resolved.json()["status"] == "resolved"
    assert reloaded.status_code == 200
    assert reloaded.json()["items"][0]["review_id"] == review_id
    db_path.unlink()


def test_staff_review_queue_requires_persistence_configuration(monkeypatch) -> None:
    monkeypatch.delenv("TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL", raising=False)
    monkeypatch.setenv("TOWNLIGHT_PROCUREMENT_STAFF_API_KEY", "test-staff-key")
    _dispose_workpaper_repository()

    response = client.get(
        "/api/v1/townlight_procurement/staff/reviews",
        headers={"X-Townlight-Procurement-Role": "staff", "X-Townlight-Procurement-Staff-Key": "test-staff-key"},
    )

    monkeypatch.delenv("TOWNLIGHT_PROCUREMENT_STAFF_API_KEY")

    assert response.status_code == 503
    assert "Set TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL" in response.json()["detail"]["fix"]


def test_get_rfp_without_persistence_returns_actionable_503(monkeypatch) -> None:
    monkeypatch.delenv("TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL", raising=False)
    monkeypatch.setenv("TOWNLIGHT_PROCUREMENT_STAFF_API_KEY", "test-staff-key")
    _dispose_workpaper_repository()
    headers = {
        "X-Townlight-Procurement-Role": "staff",
        "X-Townlight-Procurement-Staff-Key": "test-staff-key",
    }
    response = client.get(
        "/api/v1/townlight_procurement/rfps/draft/example", headers=headers
    )
    monkeypatch.delenv("TOWNLIGHT_PROCUREMENT_STAFF_API_KEY")
    assert response.status_code == 503
    assert "Set TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL" in response.json()["detail"]["fix"]


def test_get_award_packet_missing_id_returns_actionable_404(monkeypatch, tmp_path: Path) -> None:
    db_path = tmp_path / "townlight_procurement-missing.db"
    monkeypatch.setenv(
        "TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL", f"sqlite+pysqlite:///{db_path.as_posix()}"
    )
    monkeypatch.setenv("TOWNLIGHT_PROCUREMENT_STAFF_API_KEY", "test-staff-key")
    _dispose_workpaper_repository()
    headers = {
        "X-Townlight-Procurement-Role": "staff",
        "X-Townlight-Procurement-Staff-Key": "test-staff-key",
    }
    response = client.get(
        "/api/v1/townlight_procurement/award-packet/missing", headers=headers
    )
    _dispose_workpaper_repository()
    monkeypatch.delenv("TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL")
    monkeypatch.delenv("TOWNLIGHT_PROCUREMENT_STAFF_API_KEY")

    assert response.status_code == 404
    assert "POST /api/v1/townlight_procurement/award-packet" in response.json()["detail"]["fix"]
    db_path.unlink()


def test_persisted_workpaper_routes_require_staff_key(monkeypatch) -> None:
    monkeypatch.delenv("TOWNLIGHT_PROCUREMENT_WORKPAPER_DB_URL", raising=False)
    monkeypatch.setenv("TOWNLIGHT_PROCUREMENT_STAFF_API_KEY", "test-staff-key")
    _dispose_workpaper_repository()
    headers = {
        "X-Townlight-Procurement-Role": "staff",
        "X-Townlight-Procurement-Staff-Key": "test-staff-key",
    }
    missing = client.post(
        "/api/v1/townlight_procurement/rfps/draft",
        json={
            "procurement_title": "Bridge design RFP",
            "procurement_type": "professional services",
            "city_need": "Bridge inspection and design support.",
        },
    )
    wrong = client.post(
        "/api/v1/townlight_procurement/award-packet",
        headers={**headers, "X-Townlight-Procurement-Staff-Key": "wrong-key"},
        json={"title": "Bridge design award", "solicitation_id": "rfp-2026-001"},
    )
    monkeypatch.delenv("TOWNLIGHT_PROCUREMENT_STAFF_API_KEY")
    unconfigured = client.get(
        "/api/v1/townlight_procurement/rfps/draft/example", headers=headers
    )
    assert missing.status_code == 403
    assert missing.json()["detail"]["message"] == "Staff role required."
    assert wrong.status_code == 403
    assert wrong.json()["detail"]["message"] == "Staff API key is missing or invalid."
    assert unconfigured.status_code == 503
    assert unconfigured.json()["detail"]["message"] == "Staff API key auth is not configured."
