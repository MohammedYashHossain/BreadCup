# BreadCup

BreadCup is a small full-stack dashboard for comparing World Cup prediction-market prices with an independent tournament model.

The app uses sample Kalshi-like binary market data, converts prices into implied probabilities, runs an Elo-based Monte Carlo simulation, and surfaces the largest gaps between the market price and the model estimate.

This project is for analytics and software demonstration only. It does not connect to a brokerage, execute trades, use real money, or provide financial advice.

## Features

- FastAPI backend with typed response models
- Deterministic Elo + Monte Carlo tournament simulation
- Sample market data provider with a clear path for a real API integration
- Edge and confidence scoring based on probability gap, spread, and liquidity
- Next.js dashboard with sortable market comparisons
- Market detail pages with model summary and explanation text
- Methodology page documenting assumptions and limitations
- Backend unit tests for Elo, simulation, and edge calculations

## Architecture

```text
Sample market data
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
    kalshi/       Sample market data client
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

The current simulator uses a fixed 16-team knockout bracket. Each simulation records whether a team reaches the quarterfinal, semifinal, final, and wins the tournament. The model probability shown in the dashboard is the simulated title probability.

Edge is calculated as:

```text
edge = model_probability - market_price
```

Confidence labels are simple heuristics based on edge size, bid-ask spread, and displayed liquidity.

## Assumptions and limitations

- Market data is sampled locally by default; no live market API is called.
- The tournament model is a simplified 16-team knockout bracket, not the full 48-team World Cup format.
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

## Next steps

- Replace the sample client with authenticated market-data ingestion.
- Model the full 48-team World Cup structure.
- Persist market snapshots for historical charts.
- Add model calibration and backtesting views.
- Incorporate injuries, news, and roster updates as model inputs.
- Add CI for backend tests and frontend builds.
