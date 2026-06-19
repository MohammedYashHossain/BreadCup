from pathlib import Path

from fastapi.testclient import TestClient

from app.config import settings
from app.database import init_db
from app.main import app
from app.services.market_service import market_service


def configure_test_database(tmp_path: Path) -> None:
    settings.database_path = str(tmp_path / "breadcup-test.sqlite3")
    market_service.kalshi_client.source = "sample"
    init_db()


def test_health_endpoint() -> None:
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "BreadCup API"}


def test_markets_endpoint_returns_sorted_comparisons(tmp_path: Path) -> None:
    configure_test_database(tmp_path)
    client = TestClient(app)

    response = client.get("/api/markets")

    assert response.status_code == 200
    markets = response.json()
    assert len(markets) == 48
    edges = [abs(market["edge"]) for market in markets]
    assert edges == sorted(edges, reverse=True)
    assert {"ticker", "market_price", "model_probability", "edge", "confidence"} <= set(
        markets[0]
    )


def test_market_detail_records_snapshot_history(tmp_path: Path) -> None:
    configure_test_database(tmp_path)
    client = TestClient(app)

    detail_response = client.get("/api/markets/WCUP-2026-BRA")
    snapshot_response = client.get("/api/markets/WCUP-2026-BRA/snapshots")

    assert detail_response.status_code == 200
    assert snapshot_response.status_code == 200
    snapshots = snapshot_response.json()
    assert len(snapshots) == 1
    assert snapshots[0]["ticker"] == "WCUP-2026-BRA"
    assert snapshots[0]["market_price"] == detail_response.json()["market_price"]


def test_unknown_market_returns_404(tmp_path: Path) -> None:
    configure_test_database(tmp_path)
    client = TestClient(app)

    response = client.get("/api/markets/WCUP-2026-XYZ")

    assert response.status_code == 404


def test_snapshot_limit_is_validated(tmp_path: Path) -> None:
    configure_test_database(tmp_path)
    client = TestClient(app)

    response = client.get("/api/markets/WCUP-2026-BRA/snapshots?limit=0")

    assert response.status_code == 422
