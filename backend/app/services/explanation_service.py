from app.models import KalshiMarket, SimulationResult
from app.simulation.teams import TEAMS


def _elo_phrase(team_name: str) -> str:
    ordered = sorted(TEAMS, key=lambda team: int(team["elo"]), reverse=True)
    rank = [team["name"] for team in ordered].index(team_name) + 1
    if rank <= 4:
        return "among the strongest in the field"
    if rank <= 8:
        return "solidly in the top half of the simulated field"
    return "a longer-shot profile in the simulated field"


def generate_market_explanation(
    market: KalshiMarket,
    simulation_result: SimulationResult,
    edge: float,
    confidence: str,
) -> str:
    direction = "above" if edge > 0 else "below" if edge < 0 else "in line with"
    edge_points = edge * 100
    market_percent = market.last_price
    model_percent = simulation_result.win_probability * 100
    spread = (market.yes_ask - market.yes_bid) / 100

    return (
        f"BreadCup rates {market.team} {direction} the market because its Elo rating is "
        f"{_elo_phrase(market.team)} and it advances deep into the bracket in the tournament "
        f"simulation. The current market price implies a {market_percent:.1f}% chance, while "
        f"the model estimates {model_percent:.1f}%, creating a {edge_points:+.1f} percentage "
        f"point edge. Confidence is {confidence} after considering the signal size, a "
        f"{spread:.1%} bid-ask spread, and ${market.liquidity:,.0f} of displayed liquidity. "
        "This is an analytics signal only, not financial advice."
    )
