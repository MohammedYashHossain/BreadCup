import { formatEdge } from "@/lib/format";

type EdgeBadgeProps = {
  edge: number;
};

export function EdgeBadge({ edge }: EdgeBadgeProps) {
  const tone =
    edge > 0
      ? "border-emerald-400/30 bg-emerald-400/10 text-emerald-300"
      : edge < 0
        ? "border-rose-400/30 bg-rose-400/10 text-rose-300"
        : "border-slate-500/40 bg-slate-500/10 text-slate-300";

  return (
    <span className={`inline-flex min-w-20 items-center justify-center rounded-md border px-2.5 py-1 text-xs font-semibold ${tone}`}>
      {formatEdge(edge)}
    </span>
  );
}
