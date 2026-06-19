import { formatPercent } from "@/lib/format";
import type { SimulationResult } from "@/lib/types";

type SimulationSummaryProps = {
  result: SimulationResult;
};

export function SimulationSummary({ result }: SimulationSummaryProps) {
  const rows = [
    ["Group", result.group_probability],
    ["Round of 32", result.round_of_32_probability],
    ["Round of 16", result.round_of_16_probability],
    ["Quarterfinal", result.quarterfinal_probability],
    ["Semifinal", result.semifinal_probability],
    ["Final", result.final_probability],
    ["Winner", result.win_probability],
  ] as const;

  return (
    <section className="rounded-lg border border-white/10 bg-slate-900/70 p-6">
      <h2 className="text-lg font-semibold text-white">Simulation summary</h2>
      <div className="mt-5 grid gap-3">
        {rows.map(([label, value]) => (
          <div key={label} className="grid grid-cols-[120px_1fr_72px] items-center gap-4">
            <span className="text-sm text-slate-400">{label}</span>
            <div className="h-2 overflow-hidden rounded-full bg-slate-800">
              <div className="h-full rounded-full bg-cyan-300" style={{ width: `${value * 100}%` }} />
            </div>
            <span className="text-right text-sm font-medium text-slate-200">{formatPercent(value)}</span>
          </div>
        ))}
      </div>
    </section>
  );
}
