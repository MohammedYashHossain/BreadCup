# BreadCup

BreadCup is a full-stack World Cup prediction market intelligence dashboard. It compares Kalshi-style binary market prices against an independent Elo + Monte Carlo simulation model to surface model-market disagreements. The MVP uses mock market data and a simplified 16-team knockout tournament model, making it safe, local-first, and portfolio-ready.

BreadCup does not execute trades, use real money, or provide financial advice.

## Why this project is interesting

BreadCup combines product engineering, data modeling, API design, and explanatory AI-style analysis in one focused system. It demonstrates how a market data workflow can be made explainable: prices become implied probabilities, simulation outputs become model probabilities, and edge calculations are paired with spread and liquidity caveats.

## Architecture

```text
Mock Kalshi-Style Markets
        v
FastAPI Market Service
        v
Elo + Monte Carlo Simulator
        v
Edge Detection Engine
        v
Explanation Service
        v
Next.js BreadCup Dashboard
```

## Project structure

```text
backend/
  app/
    api/
    kalshi/
    simulation/
    services/
  tests/
frontend/
  app/
  components/
  lib/
```

## Setup

Run the backend:

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Run the frontend in another terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend calls the backend at `http://localhost:8000`.

## Docker Compose

```bash
docker compose up --build
```

Then open `http://localhost:3000`.

## API endpoints

- `GET /health` returns API health.
- `GET /api/markets` returns sorted market comparisons.
- `GET /api/markets/{ticker}` returns a detailed market explanation and simulation summary.
- `POST /api/simulate` runs the tournament simulator for a requested number of simulations.

## Model methodology

Kalshi-style binary prices are quoted in cents, so BreadCup maps `last_price` to a market-implied probability with `last_price / 100`.

The Elo model uses:

```text
1 / (1 + 10 ** ((team_b_elo - team_a_elo) / 400))
```

The Monte Carlo model simulates a deterministic 16-team knockout bracket with a fixed random seed by default. Since every team starts in the Round of 16, `round_of_16_probability` is `1.0` for all teams. Quarterfinal, semifinal, final, and win probabilities are estimated from simulated advancement counts.

Edge is calculated as:

```text
model_probability - market_price
```

Confidence labels account for edge size, bid-ask spread, and liquidity.

## Limitations

- Uses mock Kalshi-style market data by default.
- Uses a simplified 16-team knockout simulation.
- Does not model the full 48-team group stage and knockout bracket.
- Does not account for injuries, lineups, tactical matchups, weather, travel, rest days, or full tournament logistics.
- Does not make trading recommendations or execute trades.
- Does not provide financial advice.

## Future improvements

- Real Kalshi API integration
- Full 48-team World Cup simulation
- Live price history tracking
- TimescaleDB for market time series
- News and injury sentiment pipeline
- LLM-powered analyst reports
- Backtesting engine
- Paper-trading sandbox
- Liquidity-aware position sizing
- Model calibration dashboard
- Market microstructure analysis
- Historical World Cup model validation

## Recruiter-facing summary

Built BreadCup, a full-stack prediction-market intelligence platform that ingests Kalshi-style World Cup market data, runs an Elo-based Monte Carlo tournament simulator, detects model-market probability gaps, and generates analyst-style explanations with liquidity and spread caveats.

## Suggested first commit

```bash
git commit -m "feat: build BreadCup MVP with Kalshi-style market edge dashboard"
```
