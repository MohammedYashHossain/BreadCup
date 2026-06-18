"use client";

import {
  Bar,
  BarChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";

import { EdgeBadge } from "@/components/EdgeBadge";
import { formatCurrency, formatPercent } from "@/lib/format";
import type { MarketDetail } from "@/lib/types";

type MarketDetailCardProps = {
  market: MarketDetail;
};

export function MarketDetailCard({ market }: MarketDetailCardProps) {
  const chartData = [
    { name: "Market", probability: market.market_price },
    { name: "BreadCup", probability: market.model_probability },
  ];

  return (
    <section className="grid gap-6 lg:grid-cols-[1.05fr_0.95fr]">
      <div className="rounded-lg border border-white/10 bg-slate-900/70 p-6">
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div>
            <p className="text-sm text-slate-400">{market.team}</p>
            <h1 className="mt-2 text-3xl font-semibold text-white">{market.title}</h1>
          </div>
          <EdgeBadge edge={market.edge} />
        </div>

        <div className="mt-8 grid gap-4 sm:grid-cols-2">
          <Metric label="Market-implied probability" value={formatPercent(market.market_price)} />
          <Metric label="BreadCup model probability" value={formatPercent(market.model_probability)} />
          <Metric label="Bid / Ask" value={`${formatPercent(market.bid)} / ${formatPercent(market.ask)}`} />
          <Metric label="Spread" value={formatPercent(market.spread)} />
          <Metric label="Volume" value={formatCurrency(market.volume)} />
          <Metric label="Liquidity" value={formatCurrency(market.liquidity)} />
        </div>

        <div className="mt-6 rounded-lg border border-white/10 bg-black/20 p-5">
          <p className="text-xs font-medium uppercase tracking-[0.18em] text-slate-500">Analyst explanation</p>
          <p className="mt-3 leading-7 text-slate-300">{market.explanation}</p>
        </div>
      </div>

      <div className="rounded-lg border border-white/10 bg-slate-900/70 p-6">
        <h2 className="text-lg font-semibold text-white">Probability comparison</h2>
        <div className="mt-6 h-80">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={chartData}>
              <CartesianGrid stroke="#1e293b" vertical={false} />
              <XAxis dataKey="name" stroke="#94a3b8" tickLine={false} axisLine={false} />
              <YAxis
                stroke="#94a3b8"
                tickFormatter={(value) => `${Number(value) * 100}%`}
                tickLine={false}
                axisLine={false}
              />
              <Tooltip
                cursor={{ fill: "rgba(148, 163, 184, 0.08)" }}
                formatter={(value) => formatPercent(Number(value))}
                contentStyle={{
                  background: "#020617",
                  border: "1px solid rgba(255,255,255,0.12)",
                  borderRadius: 8,
                  color: "#e2e8f0",
                }}
              />
              <Bar dataKey="probability" fill="#34d399" radius={[6, 6, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
        <p className="mt-4 text-sm leading-6 text-slate-400">
          Analytics only. BreadCup does not execute trades, use real money, or provide financial advice.
        </p>
      </div>
    </section>
  );
}

function Metric({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-lg border border-white/10 bg-slate-950/50 p-4">
      <p className="text-xs font-medium uppercase tracking-[0.16em] text-slate-500">{label}</p>
      <p className="mt-2 text-xl font-semibold text-white">{value}</p>
    </div>
  );
}
