"use client";

import { useMemo } from "react";
import { useRouter } from "next/navigation";

import { EdgeBadge } from "@/components/EdgeBadge";
import { ProbabilityBar } from "@/components/ProbabilityBar";
import { formatCurrency, formatPercent } from "@/lib/format";
import type { MarketComparison } from "@/lib/types";

type MarketTableProps = {
  markets: MarketComparison[];
};

function confidenceClass(confidence: MarketComparison["confidence"]): string {
  if (confidence === "Strong") {
    return "border-emerald-400/30 bg-emerald-400/10 text-emerald-300";
  }
  if (confidence === "Medium") {
    return "border-amber-400/30 bg-amber-400/10 text-amber-300";
  }
  return "border-slate-500/40 bg-slate-500/10 text-slate-300";
}

export function MarketTable({ markets }: MarketTableProps) {
  const router = useRouter();
  const sortedMarkets = useMemo(
    () => [...markets].sort((a, b) => Math.abs(b.edge) - Math.abs(a.edge)),
    [markets],
  );

  return (
    <div className="overflow-hidden rounded-lg border border-white/10 bg-slate-950/60">
      <div className="overflow-x-auto">
        <table className="w-full min-w-[960px] border-collapse text-left">
          <thead className="border-b border-white/10 bg-white/[0.03] text-xs uppercase tracking-[0.16em] text-slate-500">
            <tr>
              <th className="px-5 py-4 font-semibold">Market</th>
              <th className="px-5 py-4 font-semibold">Market Price</th>
              <th className="px-5 py-4 font-semibold">BreadCup Probability</th>
              <th className="px-5 py-4 font-semibold">Edge</th>
              <th className="px-5 py-4 font-semibold">Spread</th>
              <th className="px-5 py-4 font-semibold">Liquidity</th>
              <th className="px-5 py-4 font-semibold">Confidence</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-white/10">
            {sortedMarkets.map((market) => (
              <tr
                key={market.ticker}
                className="cursor-pointer transition hover:bg-white/[0.04]"
                onClick={() => router.push(`/markets/${market.ticker}`)}
              >
                <td className="px-5 py-4">
                  <div>
                    <p className="font-medium text-white">{market.title}</p>
                    <p className="mt-1 text-xs text-slate-500">{market.ticker}</p>
                  </div>
                </td>
                <td className="px-5 py-4 text-sm font-medium text-slate-200">{formatPercent(market.market_price)}</td>
                <td className="px-5 py-4">
                  <div className="w-56">
                    <ProbabilityBar marketProbability={market.market_price} modelProbability={market.model_probability} />
                  </div>
                </td>
                <td className="px-5 py-4">
                  <EdgeBadge edge={market.edge} />
                </td>
                <td className="px-5 py-4 text-sm text-slate-300">{formatPercent(market.spread)}</td>
                <td className="px-5 py-4 text-sm text-slate-300">{formatCurrency(market.liquidity)}</td>
                <td className="px-5 py-4">
                  <span className={`inline-flex rounded-md border px-2.5 py-1 text-xs font-semibold ${confidenceClass(market.confidence)}`}>
                    {market.confidence}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
