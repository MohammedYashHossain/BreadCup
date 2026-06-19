import Link from "next/link";
import { notFound } from "next/navigation";

import { MarketDetailCard } from "@/components/MarketDetailCard";
import { SimulationSummary } from "@/components/SimulationSummary";
import { SnapshotHistory } from "@/components/SnapshotHistory";
import { getMarket, getMarketSnapshots } from "@/lib/api";

export const dynamic = "force-dynamic";

type MarketPageProps = {
  params: Promise<{
    ticker: string;
  }>;
};

export default async function MarketPage({ params }: MarketPageProps) {
  const { ticker } = await params;
  let market;
  try {
    market = await getMarket(ticker);
  } catch {
    notFound();
  }
  const snapshots = await getMarketSnapshots(ticker);

  return (
    <main className="mx-auto max-w-7xl px-6 py-10">
      <Link href="/" className="text-sm font-medium text-cyan-300 transition hover:text-cyan-200">
        Back to dashboard
      </Link>
      <div className="mt-6">
        <MarketDetailCard market={market} />
      </div>
      <div className="mt-6">
        <SimulationSummary result={market.simulation_summary} />
      </div>
      <div className="mt-6">
        <SnapshotHistory snapshots={snapshots} />
      </div>
    </main>
  );
}
