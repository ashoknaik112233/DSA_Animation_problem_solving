import { LEVELS, LEVEL_LABEL, type LevelKey } from '../lib/types';
import { CheckIcon } from './Icons';

const DOT: Record<LevelKey, string> = { brute: 'bg-brute', better: 'bg-better', optimal: 'bg-optimal' };
const ACTIVE: Record<LevelKey, string> = {
  brute: 'border-brute/60 bg-brute/10',
  better: 'border-better/60 bg-better/10',
  optimal: 'border-optimal/60 bg-optimal/10',
};
const TEXT: Record<LevelKey, string> = { brute: 'text-brute', better: 'text-better', optimal: 'text-optimal' };

interface Props {
  /** 'mine' when the learner's own code tab is open: no level is highlighted. */
  active: LevelKey | 'mine';
  onSelect: (l: LevelKey) => void;
  complexity: Record<LevelKey, { time?: string; space?: string }>;
  done: Partial<Record<LevelKey, boolean>>;
  steps: Partial<Record<LevelKey, string>>;
  /** Extra tab after the three levels (the learner's own code). */
  extra?: React.ReactNode;
}

/** The Brute → Better → Optimal switcher: three compact segments in one row. */
export function LevelPath({ active, onSelect, complexity, done, steps, extra }: Props) {
  return (
    <div className={`grid gap-1.5 ${extra ? 'grid-cols-2 sm:grid-cols-4' : 'grid-cols-3'}`} role="tablist" aria-label="Solution level">
      {LEVELS.map((l, i) => {
        const isActive = l === active;
        return (
          <button
            key={l}
            type="button"
            role="tab"
            aria-selected={isActive}
            aria-label={`${LEVEL_LABEL[l]} solution${done[l] ? ' (watched)' : ''}: time ${complexity[l].time ?? 'unknown'}, space ${complexity[l].space ?? 'unknown'}`}
            onClick={() => onSelect(l)}
            className={`flex min-h-[44px] min-w-0 items-center gap-2 rounded-xl border px-2.5 py-1.5 text-left transition-colors ${
              isActive ? ACTIVE[l] : 'border-line bg-surface/60 hover:bg-surface2'
            }`}
          >
            <span className={`flex h-6 w-6 shrink-0 items-center justify-center rounded-full text-[11px] font-bold text-white ${DOT[l]} ${isActive ? '' : 'opacity-60'}`}>
              {done[l] ? <CheckIcon size={13} /> : i + 1}
            </span>
            <span className="min-w-0">
              <span className={`block truncate text-sm font-semibold leading-tight ${isActive ? TEXT[l] : ''}`}>{LEVEL_LABEL[l]}</span>
              <span className="block truncate font-mono text-[11px] leading-tight text-muted">
                {complexity[l].time ?? '–'}
                {steps[l] && <span className={extra ? 'hidden 2xl:inline' : ''}> · {steps[l]} steps</span>}
              </span>
            </span>
          </button>
        );
      })}
      {extra}
    </div>
  );
}
