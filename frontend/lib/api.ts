import type { MarketComparison, MarketDetail, MarketSnapshot, SimulationResponse } from "./types";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...init,
    cache: "no-store",
    headers: {
      "Content-Type": "application/json",
      ...init?.headers,
    },
  });

  if (!response.ok) {
    throw new Error(`BreadCup API request failed: ${response.status}`);
  }

  return response.json() as Promise<T>;
}

export function getMarkets(): Promise<MarketComparison[]> {
  return request<MarketComparison[]>("/api/markets");
}

export function getMarket(ticker: string): Promise<MarketDetail> {
  return request<MarketDetail>(`/api/markets/${ticker}`);
}

export function getMarketSnapshots(ticker: string): Promise<MarketSnapshot[]> {
  return request<MarketSnapshot[]>(`/api/markets/${ticker}/snapshots`);
}

export function runSimulation(simulations: number): Promise<SimulationResponse> {
  return request<SimulationResponse>("/api/simulate", {
    method: "POST",
    body: JSON.stringify({ simulations }),
  });
}
