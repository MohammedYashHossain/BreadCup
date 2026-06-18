import { formatPercent } from "@/lib/format";

type ProbabilityBarProps = {
  marketProbability: number;
  modelProbability: number;
};

export function ProbabilityBar({ marketProbability, modelProbability }: ProbabilityBarProps) {
  return (
    <div className="space-y-2">
      <div className="space-y-1">
        <div className="flex items-center justify-between text-xs text-slate-400">
          <span>Market</span>
          <span>{formatPercent(marketProbability)}</span>
        </div>
        <div className="h-2 overflow-hidden rounded-full bg-slate-800">
          <div className="h-full rounded-full bg-slate-500" style={{ width: `${marketProbability * 100}%` }} />
        </div>
      </div>
      <div className="space-y-1">
        <div className="flex items-center justify-between text-xs text-slate-400">
          <span>BreadCup</span>
          <span>{formatPercent(modelProbability)}</span>
        </div>
        <div className="h-2 overflow-hidden rounded-full bg-slate-800">
          <div className="h-full rounded-full bg-emerald-400" style={{ width: `${modelProbability * 100}%` }} />
        </div>
      </div>
    </div>
  );
}
