import re
from typing import Any

import httpx

from app.config import settings
from app.models import KalshiMarket
from app.simulation.teams import TEAMS, normalize_team_name

SAMPLE_LAST_PRICES = {
    "Spain": 16,
    "France": 16,
    "England": 10,
    "Portugal": 10,
    "Argentina": 8,
    "Brazil": 7,
    "Netherlands": 6,
    "Germany": 5,
    "Belgium": 4,
    "Uruguay": 3,
    "Colombia": 3,
    "Morocco": 3,
    "United States": 2,
    "Norway": 2,
    "Croatia": 2,
    "Mexico": 2,
    "Switzerland": 2,
    "Japan": 1,
    "Sweden": 1,
    "Ecuador": 1,
    "Austria": 1,
    "Türkiye": 1,
    "Senegal": 1,
}

OUTRIGHT_TERMS = ("world cup", "cup winner", "win the world cup", "win world cup")
PROP_TERMS = (
    "wins by",
    "over ",
    "under ",
    "goals",
    "both teams",
    "tie",
    "draw",
    ",",
)


def _team_code(team: str) -> str:
    letters = re.sub(r"[^A-Z]", "", team.upper())
    return letters[:3] or "TBD"


def _sample_market_for_team(team: str, index: int) -> KalshiMarket:
    last_price = SAMPLE_LAST_PRICES.get(team, 1)
    bid = max(last_price - 1, 0)
    ask = min(last_price + 1, 99)
    volume = max(5_000, int(140_000 / (index + 1)))
    liquidity = max(2_500, int(60_000 / (index + 1)))

    return KalshiMarket(
        ticker=f"WCUP-2026-{_team_code(team)}",
        title=f"{team} to win the 2026 World Cup",
        team=team,
        yes_bid=bid,
        yes_ask=ask,
        last_price=last_price,
        volume=volume,
        liquidity=liquidity,
    )


def sample_world_cup_markets() -> list[KalshiMarket]:
    teams = [str(team["name"]) for team in TEAMS]
    return [_sample_market_for_team(team, index) for index, team in enumerate(teams)]


class KalshiClient:
    def __init__(
        self,
        source: str | None = None,
        api_base_url: str | None = None,
        market_query: str | None = None,
    ) -> None:
        self.source = source or settings.kalshi_market_source
        self.api_base_url = (api_base_url or settings.kalshi_api_base_url).rstrip("/")
        self.market_query = market_query or settings.kalshi_market_query

    def fetch_world_cup_markets(self) -> list[KalshiMarket]:
        if self.source == "sample":
            return sample_world_cup_markets()

        try:
            live_markets = self._fetch_live_world_cup_markets()
        except (httpx.HTTPError, ValueError):
            if self.source == "live":
                raise
            return sample_world_cup_markets()

        if self.source == "live":
            return live_markets
        if len(live_markets) >= settings.kalshi_min_live_markets:
            return live_markets
        return sample_world_cup_markets()

    def _fetch_live_world_cup_markets(self) -> list[KalshiMarket]:
        markets_by_team: dict[str, KalshiMarket] = {}
        queries = [
            self.market_query,
            "World Cup winner",
            "2026 World Cup winner",
            "World Cup champion",
        ]

        with httpx.Client(timeout=settings.kalshi_timeout_seconds) as client:
            for query in dict.fromkeys(queries):
                response = client.get(
                    f"{self.api_base_url}/markets",
                    params={"limit": 200, "search": query},
                )
                response.raise_for_status()
                for raw_market in response.json().get("markets", []):
                    parsed = self._parse_live_market(raw_market)
                    if parsed is None:
                        continue
                    current = markets_by_team.get(parsed.team)
                    if current is None or parsed.liquidity > current.liquidity:
                        markets_by_team[parsed.team] = parsed

        return list(markets_by_team.values())

    def _parse_live_market(self, raw_market: dict[str, Any]) -> KalshiMarket | None:
        if raw_market.get("status") != "active":
            return None

        title = str(raw_market.get("title") or "")
        subtitle = str(raw_market.get("yes_sub_title") or raw_market.get("subtitle") or "")
        searchable = f"{title} {subtitle}".lower()
        if not any(term in searchable for term in OUTRIGHT_TERMS):
            return None
        if any(term in searchable for term in PROP_TERMS):
            return None

        team = self._extract_team(title, subtitle)
        if team is None:
            return None

        return KalshiMarket(
            ticker=str(raw_market["ticker"]),
            title=title or f"{team} to win the 2026 World Cup",
            team=team,
            yes_bid=self._dollars_to_cents(raw_market.get("yes_bid_dollars")),
            yes_ask=self._dollars_to_cents(raw_market.get("yes_ask_dollars")),
            last_price=self._dollars_to_cents(raw_market.get("last_price_dollars")),
            volume=self._float_to_int(raw_market.get("volume_fp")),
            liquidity=self._dollars_to_whole(raw_market.get("liquidity_dollars")),
        )

    def _extract_team(self, title: str, subtitle: str) -> str | None:
        searchable = f"{title} {subtitle}".lower()
        for team in TEAMS:
            canonical = str(team["name"])
            names = {canonical, *[alias for alias, target in _alias_items() if target == canonical]}
            for name in names:
                if name.lower() in searchable:
                    return normalize_team_name(name)
        return None

    @staticmethod
    def _dollars_to_cents(value: Any) -> int:
        if value in (None, ""):
            return 0
        return max(0, min(100, round(float(value) * 100)))

    @staticmethod
    def _float_to_int(value: Any) -> int:
        if value in (None, ""):
            return 0
        return max(0, round(float(value)))

    @staticmethod
    def _dollars_to_whole(value: Any) -> int:
        if value in (None, ""):
            return 0
        return max(0, round(float(value)))


def _alias_items() -> list[tuple[str, str]]:
    from app.simulation.teams import TEAM_ALIASES

    return list(TEAM_ALIASES.items())
