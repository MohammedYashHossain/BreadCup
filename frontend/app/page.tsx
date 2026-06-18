import Link from "next/link";

import { MarketTable } from "@/components/MarketTable";
import { StatCard } from "@/components/StatCard";
import { formatEdge, formatPercent } from "@/lib/format";
import { getMarkets } from "@/lib/api";

export const dynamic = "force-dynamic";

export default async function HomePage() {
  const markets = await getMarkets();
  const averageAbsEdge = markets.reduce((sum, market) => sum + Math.abs(market.edge), 0) / markets.length;
  const strongest = markets.reduce((best, market) => (Math.abs(market.edge) > Math.abs(best.edge) ? market : best), markets[0]);
  const strongSignals = markets.filter((market) => market.confidence === "Strong").length;

  return (
    <main>
      <section className="mx-auto max-w-7xl px-6 py-10">
        <div className="grid gap-8 lg:grid-cols-[1fr_360px] lg:items-end">
          <div>
            <h1 className="text-5xl font-semibold tracking-tight text-white sm:text-6xl">BreadCup</h1>
            <p className="mt-5 max-w-3xl text-lg leading-8 text-slate-300">
              World Cup prediction market intelligence powered by Elo simulation and Kalshi-style market data.
            </p>
            <div className="mt-6 rounded-lg border border-amber-300/20 bg-amber-300/10 p-4 text-sm leading-6 text-amber-100">
              Analytics only. BreadCup does not execute trades, use real money, or provide financial advice.
            </div>
          </div>
          <div className="flex lg:justify-end">
            <Link
              href="/methodology"
              className="inline-flex h-11 items-center justify-center rounded-md border border-white/10 bg-white text-sm font-semibold text-slate-950 transition hover:bg-slate-200"
            >
              Methodology
            </Link>
          </div>
        </div>

        <div className="mt-10 grid gap-4 md:grid-cols-2 xl:grid-cols-4">
          <StatCard label="Markets" value={String(markets.length)} detail="Mock Kalshi-style contracts" />
          <StatCard label="Avg abs edge" value={formatPercent(averageAbsEdge)} detail="Mean model-market gap" />
          <StatCard label="Strongest edge" value={formatEdge(strongest.edge)} detail={strongest.team} />
          <StatCard label="Strong signals" value={String(strongSignals)} detail="Liquidity and spread adjusted" />
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-6 pb-14">
        <div className="mb-4 flex flex-wrap items-end justify-between gap-3">
          <div>
            <h2 className="text-2xl font-semibold text-white">Market disagreements</h2>
            <p className="mt-2 text-sm text-slate-400">Sorted by absolute edge descending.</p>
          </div>
        </div>
        <MarketTable markets={markets} />
      </section>
    </main>
  );
}
