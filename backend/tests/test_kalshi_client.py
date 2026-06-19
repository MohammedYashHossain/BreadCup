from app.kalshi.client import KalshiClient, sample_world_cup_markets


def test_sample_markets_cover_full_world_cup_field() -> None:
    markets = sample_world_cup_markets()

    assert len(markets) == 48
    assert len({market.team for market in markets}) == 48
    assert all("2026 World Cup" in market.title for market in markets)


def test_live_parser_rejects_match_props() -> None:
    client = KalshiClient(source="sample")

    parsed = client._parse_live_market(
        {
            "status": "active",
            "ticker": "KXWCSPREAD-EXAMPLE-BRA2",
            "title": "Brazil wins by more than 1.5 goals",
            "yes_bid_dollars": "0.4000",
            "yes_ask_dollars": "0.4200",
            "last_price_dollars": "0.4100",
            "volume_fp": "100.00",
            "liquidity_dollars": "50.0000",
        }
    )

    assert parsed is None


def test_live_parser_accepts_outright_contract() -> None:
    client = KalshiClient(source="sample")

    parsed = client._parse_live_market(
        {
            "status": "active",
            "ticker": "KXWCUP-2026-BRA",
            "title": "Brazil to win the 2026 World Cup",
            "yes_bid_dollars": "0.0600",
            "yes_ask_dollars": "0.0800",
            "last_price_dollars": "0.0700",
            "volume_fp": "1200.00",
            "liquidity_dollars": "500.0000",
        }
    )

    assert parsed is not None
    assert parsed.team == "Brazil"
    assert parsed.last_price == 7
    assert parsed.liquidity == 500
