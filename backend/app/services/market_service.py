from fastapi import HTTPException

from app.config import settings
from app.kalshi.client import KalshiClient
from app.models import KalshiMarket, MarketComparison, MarketDetail, SimulationResult
from app.services.edge_service import calculate_edge, confidence_label, edge_label
from app.services.explanation_service import generate_market_explanation
from app.simulation.monte_carlo import run_tournament_simulation


class MarketService:
    def __init__(self, kalshi_client: KalshiClient | None = None) -> None:
        self.kalshi_client = kalshi_client or KalshiClient()

    def list_markets(self) -> list[MarketComparison]:
        markets = self.kalshi_client.fetch_world_cup_markets()
        simulation_by_team = self._simulation_by_team()
        comparisons = [
            self._build_comparison(market, simulation_by_team[market.team])
            for market in markets
            if market.team in simulation_by_team
        ]
        return sorted(comparisons, key=lambda item: abs(item.edge), reverse=True)

    def get_market_detail(self, ticker: str) -> MarketDetail:
        markets = self.kalshi_client.fetch_world_cup_markets()
        market = next((item for item in markets if item.ticker == ticker), None)
        if market is None:
            raise HTTPException(status_code=404, detail="Market not found")

        simulation = self._simulation_by_team().get(market.team)
        if simulation is None:
            raise HTTPException(status_code=404, detail="Simulation result not found")

        comparison = self._build_comparison(market, simulation)
        explanation = generate_market_explanation(
            market=market,
            simulation_result=simulation,
            edge=comparison.edge,
            confidence=comparison.confidence,
        )
        return MarketDetail(
            **comparison.model_dump(),
            explanation=explanation,
            simulation_summary=simulation,
        )

    def _simulation_by_team(self) -> dict[str, SimulationResult]:
        results = run_tournament_simulation(settings.default_simulations, settings.random_seed)
        return {result.team: result for result in results}

    def _build_comparison(
        self,
        market: KalshiMarket,
        simulation: SimulationResult,
    ) -> MarketComparison:
        market_price = market.last_price / 100
        bid = market.yes_bid / 100
        ask = market.yes_ask / 100
        spread = ask - bid
        edge = calculate_edge(simulation.win_probability, market_price)

        return MarketComparison(
            ticker=market.ticker,
            title=market.title,
            team=market.team,
            market_price=round(market_price, 4),
            model_probability=round(simulation.win_probability, 4),
            edge=round(edge, 4),
            edge_label=edge_label(edge),
            volume=market.volume,
            liquidity=market.liquidity,
            bid=round(bid, 4),
            ask=round(ask, 4),
            spread=round(spread, 4),
            confidence=confidence_label(edge, spread, market.liquidity),
        )


market_service = MarketService()
