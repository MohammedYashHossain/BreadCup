export type Confidence = "Strong" | "Medium" | "Weak";

export type MarketComparison = {
  ticker: string;
  title: string;
  team: string;
  market_price: number;
  model_probability: number;
  edge: number;
  edge_label: string;
  volume: number;
  liquidity: number;
  bid: number;
  ask: number;
  spread: number;
  confidence: Confidence;
};

export type SimulationResult = {
  team: string;
  win_probability: number;
  final_probability: number;
  semifinal_probability: number;
  quarterfinal_probability: number;
  round_of_16_probability: number;
  round_of_32_probability: number;
  group_probability: number;
};

export type MarketSnapshot = {
  ticker: string;
  market_price: number;
  model_probability: number;
  edge: number;
  created_at: string;
};

export type SimulationResponse = {
  simulations: number;
  results: SimulationResult[];
};

export type MarketDetail = MarketComparison & {
  explanation: string;
  simulation_summary: SimulationResult;
};
