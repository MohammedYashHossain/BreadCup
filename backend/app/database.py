import sqlite3
from pathlib import Path

from app.config import settings
from app.models import MarketComparison, MarketSnapshot


def get_database_path() -> Path:
    path = Path(settings.database_path)
    if not path.is_absolute():
        path = Path(__file__).resolve().parents[1] / path
    return path


def get_connection() -> sqlite3.Connection:
    database_path = get_database_path()
    database_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> None:
    with get_connection() as connection:
        _ensure_schema(connection)


def _ensure_schema(connection: sqlite3.Connection) -> None:
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS market_snapshots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticker TEXT NOT NULL,
            market_price REAL NOT NULL,
            model_probability REAL NOT NULL,
            edge REAL NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )


def save_market_snapshots(comparisons: list[MarketComparison]) -> None:
    if not comparisons:
        return

    with get_connection() as connection:
        _ensure_schema(connection)
        connection.executemany(
            """
            INSERT INTO market_snapshots (
                ticker,
                market_price,
                model_probability,
                edge
            )
            VALUES (?, ?, ?, ?)
            """,
            [
                (
                    comparison.ticker,
                    comparison.market_price,
                    comparison.model_probability,
                    comparison.edge,
                )
                for comparison in comparisons
            ],
        )


def get_market_snapshots(ticker: str, limit: int = 25) -> list[MarketSnapshot]:
    with get_connection() as connection:
        _ensure_schema(connection)
        rows = connection.execute(
            """
            SELECT ticker, market_price, model_probability, edge, created_at
            FROM market_snapshots
            WHERE ticker = ?
            ORDER BY created_at DESC, id DESC
            LIMIT ?
            """,
            (ticker, limit),
        ).fetchall()

    return [MarketSnapshot(**dict(row)) for row in rows]
