import os

from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "BreadCup API"
    frontend_origin: str = os.getenv("FRONTEND_ORIGIN", "http://localhost:3000")
    default_simulations: int = int(os.getenv("DEFAULT_SIMULATIONS", "20000"))
    random_seed: int = int(os.getenv("RANDOM_SEED", "42"))
    database_path: str = os.getenv("BREADCUP_DATABASE_PATH", "breadcup.sqlite3")
    kalshi_market_source: str = os.getenv("KALSHI_MARKET_SOURCE", "auto")
    kalshi_api_base_url: str = os.getenv(
        "KALSHI_API_BASE_URL",
        "https://api.elections.kalshi.com/trade-api/v2",
    )
    kalshi_market_query: str = os.getenv("KALSHI_MARKET_QUERY", "World Cup winner")
    kalshi_min_live_markets: int = int(os.getenv("KALSHI_MIN_LIVE_MARKETS", "24"))
    kalshi_timeout_seconds: float = float(os.getenv("KALSHI_TIMEOUT_SECONDS", "4"))


settings = Settings()
