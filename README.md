# BreadCup

BreadCup is a small full-stack dashboard for comparing World Cup prediction-market prices with an independent tournament model.

The app can query Kalshi's public market API for active World Cup outright markets, falls back to sample Kalshi-like binary prices when live data is unavailable, runs an Elo-based Monte Carlo simulation, and surfaces the largest gaps between the market price and the model estimate.

This project is for analytics and software demonstration only. It does not connect to a brokerage, execute trades, use real money, or provide financial advice.

## Features

- FastAPI backend with typed response models
- Deterministic Elo + Monte Carlo tournament simulation
- Kalshi public-market client with sample fallback for reliable local demos
- Edge and confidence scoring based on probability gap, spread, and liquidity
- Next.js dashboard with sortable market comparisons
- Market detail pages with model summary and explanation text
- Methodology page documenting assumptions and limitations
- Backend unit tests for Elo, simulation, and edge calculations

## Architecture

```text
Kalshi public markets or sample data
        v
FastAPI service layer
        v
Elo + Monte Carlo model
        v
Edge calculation
        v
Explanation generator
        v
Next.js dashboard
```

## Repository layout

```text
backend/
  app/
    api/          FastAPI route modules
    kalshi/       Kalshi public API client and sample fallback
    simulation/   Elo ratings and tournament simulation
    services/     Market comparison and explanation logic
  tests/

frontend/
  app/            Next.js App Router pages
  components/     Dashboard and market-detail components
  lib/            API client, types, and formatting helpers
```

## Running locally

Start the backend:

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Start the frontend in a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000`. The frontend expects the API at `http://localhost:8000`.

Optional local environment files can be created from the examples:

```bash
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env.local
```

Do not put real credentials in committed files. `NEXT_PUBLIC_*` values are visible in browser bundles and should not contain secrets.

By default, `KALSHI_MARKET_SOURCE=auto` tries the public Kalshi API first and falls back to sampled prices if live outright markets are unavailable, rate-limited, or too sparse. Use `sample` for deterministic demos or `live` to fail fast when live data cannot be loaded.

## Docker

```bash
docker compose up --build
```

Then open `http://localhost:3000`.

## API

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/health` | API health check |
| `GET` | `/api/markets` | Market list with model comparison, sorted by absolute edge |
| `GET` | `/api/markets/{ticker}` | Market detail, explanation, and simulation summary |
| `GET` | `/api/markets/{ticker}/snapshots` | Recent locally stored comparison snapshots |
| `POST` | `/api/simulate` | Run the tournament simulation for a requested number of trials |

## Model

Market prices are stored in cents. BreadCup converts a latest price into an implied probability with:

```text
market_price = last_price / 100
```

Match outcomes use the standard Elo win-probability formula:

```text
1 / (1 + 10 ** ((opponent_elo - team_elo) / 400))
```

The current simulator models all 48 teams in 12 groups of four, advances the top two teams in each group plus the eight strongest simulated third-place teams, then plays a 32-team knockout bracket. Each simulation records whether a team reaches the round of 32, round of 16, quarterfinal, semifinal, final, and wins the tournament. The model probability shown in the dashboard is the simulated title probability.

Edge is calculated as:

```text
edge = model_probability - market_price
```

Confidence labels are simple heuristics based on edge size, bid-ask spread, and displayed liquidity.

The backend stores timestamped comparison snapshots in SQLite when market comparisons are requested. This keeps the current app simple while leaving a path for price-history charts and calibration work.

## Assumptions and limitations

- Live market data depends on Kalshi's public API availability, search relevance, and rate limits.
- The tournament model approximates group-stage advancement and knockout seeding; it is not a match-schedule-perfect forecast.
- Snapshot history is local SQLite state and is not intended as durable production storage.
- Ratings are static and do not update from recent results.
- The model does not account for injuries, lineups, tactics, weather, travel, rest, or group-stage dynamics.
- Confidence labels are heuristics, not calibrated trading signals.
- Outputs are analytics only and are not financial advice.

## Development

Backend checks:

```bash
cd backend
pytest
ruff check .
```

Frontend checks:

```bash
cd frontend
npm run build
npm audit --omit=dev
```

The same checks run in GitHub Actions for pushes and pull requests to `main`.

## Next steps

- Add authenticated Kalshi integration with explicit event ticker configuration.
- Improve group-stage tiebreakers and knockout bracket seeding.
- Add model calibration and backtesting views.
- Incorporate injuries, news, and roster updates as model inputs.
