import { motion } from 'framer-motion';
import type { TraceResult } from '../engine/types';
import { LEVELS, LEVEL_LABEL, type LevelKey } from '../lib/types';

const BAR: Record<LevelKey, string> = { brute: 'bg-brute', better: 'bg-better', optimal: 'bg-optimal' };

export function stepLabel(t: TraceResult | undefined): string | undefined {
  if (!t) return undefined;
  return t.stopped === 'steps' ? `${t.steps.length.toLocaleString()}+` : t.steps.length.toLocaleString();
}

/** Total steps of all three levels on the same input, side by side. */
export function StepCompare({ traces, active, mine }: { traces: Partial<Record<LevelKey, TraceResult>>; active: LevelKey | 'mine'; mine?: TraceResult }) {
  const counts = LEVELS.map((l) => traces[l]?.steps.length ?? 0);
  const max = Math.max(1, ...counts, mine?.steps.length ?? 0);
  const brute = traces.brute?.steps.length;
  const optimal = traces.optimal?.steps.length;
  const ratio = brute && optimal ? brute / optimal : null;
  return (
    <div className="shrink-0 rounded-xl border border-line bg-surface p-3" title="A step is one executed line. Work inside built-ins like sorted() counts as one step.">
      <div className="mb-2 flex items-baseline justify-between gap-2">
        <h4 className="text-xs font-semibold uppercase tracking-wider text-muted">Steps on this input</h4>
        {ratio !== null && ratio > 1.05 && <span className="text-xs font-medium text-solved">Optimal runs {ratio.toFixed(1)}× fewer lines</span>}
      </div>
      <div className="space-y-1.5">
        {LEVELS.map((l, i) => (
          <div key={l} className="flex items-center gap-2 text-xs">
            <span className={`w-14 shrink-0 ${l === active ? 'font-semibold' : 'text-muted'}`}>{LEVEL_LABEL[l]}</span>
            <div className="h-2 flex-1 overflow-hidden rounded-full bg-surface2">
              {traces[l] && (
                <motion.div className={`h-full rounded-full ${BAR[l]}`} initial={{ width: 0 }} animate={{ width: `${(counts[i] / max) * 100}%` }} transition={{ duration: 0.6 }} />
              )}
            </div>
            <span className="w-14 shrink-0 text-right font-mono">{stepLabel(traces[l]) ?? '…'}</span>
          </div>
        ))}
        {mine && (
          <div className="flex items-center gap-2 text-xs">
            <span className={`w-14 shrink-0 ${active === 'mine' ? 'font-semibold' : 'text-muted'}`}>Yours</span>
            <div className="h-2 flex-1 overflow-hidden rounded-full bg-surface2">
              <motion.div className="h-full rounded-full bg-brand" initial={{ width: 0 }} animate={{ width: `${(mine.steps.length / max) * 100}%` }} transition={{ duration: 0.6 }} />
            </div>
            <span className="w-14 shrink-0 text-right font-mono">{stepLabel(mine)}</span>
          </div>
        )}
      </div>
    </div>
  );
}
