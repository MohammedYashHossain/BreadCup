import { formatEdge, formatPercent } from "@/lib/format";
import type { MarketSnapshot } from "@/lib/types";

type SnapshotHistoryProps = {
  snapshots: MarketSnapshot[];
};

export function SnapshotHistory({ snapshots }: SnapshotHistoryProps) {
  return (
    <section className="rounded-lg border border-white/10 bg-slate-900/70 p-6">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h2 className="text-lg font-semibold text-white">Recent comparison snapshots</h2>
          <p className="mt-1 text-sm text-slate-400">
            Stored locally when market comparisons are requested.
          </p>
        </div>
      </div>

      <div className="mt-5 overflow-hidden rounded-lg border border-white/10">
        <table className="w-full min-w-[620px] text-left text-sm">
          <thead className="bg-white/[0.03] text-xs uppercase tracking-[0.16em] text-slate-500">
            <tr>
              <th className="px-4 py-3 font-semibold">Captured</th>
              <th className="px-4 py-3 font-semibold">Market</th>
              <th className="px-4 py-3 font-semibold">Model</th>
              <th className="px-4 py-3 font-semibold">Edge</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-white/10">
            {snapshots.length > 0 ? (
              snapshots.slice(0, 8).map((snapshot) => (
                <tr key={`${snapshot.ticker}-${snapshot.created_at}-${snapshot.edge}`}>
                  <td className="px-4 py-3 text-slate-400">
                    {new Date(`${snapshot.created_at}Z`).toLocaleString("en-US", {
                      month: "short",
                      day: "numeric",
                      hour: "numeric",
                      minute: "2-digit",
                    })}
                  </td>
                  <td className="px-4 py-3 font-medium text-slate-200">
                    {formatPercent(snapshot.market_price)}
                  </td>
                  <td className="px-4 py-3 font-medium text-slate-200">
                    {formatPercent(snapshot.model_probability)}
                  </td>
                  <td className="px-4 py-3 font-medium text-slate-200">{formatEdge(snapshot.edge)}</td>
                </tr>
              ))
            ) : (
              <tr>
                <td className="px-4 py-5 text-slate-400" colSpan={4}>
                  No snapshots have been stored for this market yet.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </section>
  );
}
