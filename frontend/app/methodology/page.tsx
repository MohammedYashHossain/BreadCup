export default function MethodologyPage() {
  return (
    <main className="mx-auto max-w-4xl px-6 py-12">
      <h1 className="text-4xl font-semibold tracking-tight text-white">Methodology</h1>
      <p className="mt-4 text-lg leading-8 text-slate-300">
        BreadCup compares binary market prices with an independent Elo + Monte Carlo model. The output is an
        analytics view of model-market disagreement, not a trading recommendation.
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
          BreadCup models the 48-team format with 12 groups of four, simulated group-stage results, 32 knockout
          qualifiers, and a single-elimination bracket. It runs thousands of simulated tournaments, records how often
          each team reaches each round, and uses title frequency as the model probability.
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
          Live market data depends on Kalshi API availability, rate limits, and whether the public search endpoint
          returns enough outright contracts. The model approximates group-stage tiebreakers and knockout seeding. It
          does not account for injuries, lineups, tactical matchups, weather, travel, or rest days. BreadCup does not
          make trading recommendations, execute trades, use real money, or provide financial advice.
        </Section>

        <Section title="Future improvements">
          The next version should add authenticated Kalshi event configuration, improve group-stage tiebreakers and
          knockout seeding, persist richer price snapshots, and add calibration views that compare model forecasts with
          historical outcomes.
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
