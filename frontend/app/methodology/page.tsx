export default function MethodologyPage() {
  return (
    <main className="mx-auto max-w-4xl px-6 py-12">
      <h1 className="text-4xl font-semibold tracking-tight text-white">Methodology</h1>
      <p className="mt-4 text-lg leading-8 text-slate-300">
        BreadCup compares binary market prices with an independent Elo + Monte Carlo model. The output is an
        analytics signal for model-market disagreement, not a trading recommendation.
      </p>

      <div className="mt-10 space-y-6">
        <Section title="Market-implied probabilities">
          Kalshi-style binary contracts are quoted in cents. BreadCup maps the latest price to an implied
          probability by dividing by 100. A 14 cent last price becomes a 14.0% market-implied probability.
        </Section>

        <Section title="Elo model">
          Each team receives a starting Elo rating. For a matchup, BreadCup uses the standard Elo logistic formula:
          1 / (1 + 10 ** ((opponent_elo - team_elo) / 400)). Higher-rated teams are favored, but every simulated
          match remains probabilistic.
        </Section>

        <Section title="Monte Carlo simulation">
          The MVP uses a simplified 16-team tournament simulation as a proxy for futures pricing. A production
          version would model the full 48-team group stage and knockout bracket. BreadCup runs thousands of
          simulated brackets, records how often each team reaches each round, and uses title frequency as the model
          probability.
        </Section>

        <Section title="Edge detection">
          Edge is calculated as model probability minus market-implied probability. Positive edge means the model is
          higher than the market. Negative edge means the market is higher than the model. Contracts are sorted by
          absolute disagreement so the largest gaps rise first.
        </Section>

        <Section title="Spread and liquidity">
          BreadCup labels confidence using edge size, bid-ask spread, and displayed liquidity. Wide spreads and thin
          liquidity can make a signal less reliable, even when the raw model-market gap looks large.
        </Section>

        <Section title="Limitations">
          The MVP uses mock Kalshi-style market data by default. It uses a simplified 16-team knockout simulation. It
          does not account for injuries, lineups, tactical matchups, weather, travel, rest days, or full 48-team
          group-stage dynamics. BreadCup does not make trading recommendations, execute trades, use real money, or
          provide financial advice.
        </Section>

        <Section title="Future improvements">
          Real Kalshi API integration, full 48-team World Cup simulation, live price history tracking, TimescaleDB for
          market time series, news and injury sentiment pipeline, LLM-powered analyst reports, backtesting engine,
          paper-trading sandbox, liquidity-aware position sizing, model calibration dashboard, market microstructure
          analysis, and historical World Cup model validation.
        </Section>
      </div>
    </main>
  );
}

function Section({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <section className="rounded-lg border border-white/10 bg-slate-900/70 p-6">
      <h2 className="text-xl font-semibold text-white">{title}</h2>
      <p className="mt-3 leading-7 text-slate-300">{children}</p>
    </section>
  );
}
