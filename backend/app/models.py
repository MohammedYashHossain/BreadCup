from pydantic import BaseModel, Field


class KalshiMarket(BaseModel):
    ticker: str
    title: str
    team: str
    yes_bid: int = Field(ge=0, le=100)
    yes_ask: int = Field(ge=0, le=100)
    last_price: int = Field(ge=0, le=100)
    volume: int = Field(ge=0)
    liquidity: int = Field(ge=0)


class MarketComparison(BaseModel):
    ticker: str
    title: str
    team: str
    market_price: float
    model_probability: float
    edge: float
    edge_label: str
    volume: int
    liquidity: int
    bid: float
    ask: float
    spread: float
    confidence: str


class SimulationResult(BaseModel):
    team: str
    win_probability: float
    final_probability: float
    semifinal_probability: float
    quarterfinal_probability: float
    round_of_16_probability: float
    round_of_32_probability: float
    group_probability: float


class SimulationResponse(BaseModel):
    simulations: int
    results: list[SimulationResult]


class MarketSnapshot(BaseModel):
    ticker: str
    market_price: float
    model_probability: float
    edge: float
    created_at: str


class SimulationRequest(BaseModel):
    simulations: int = Field(default=20_000, ge=1, le=250_000)


class MarketDetail(MarketComparison):
    explanation: str
    simulation_summary: SimulationResult
