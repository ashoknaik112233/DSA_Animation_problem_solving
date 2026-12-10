import { motion } from 'framer-motion';
import { LEVELS, LEVEL_LABEL, type LevelKey } from '../lib/types';
import { CheckIcon } from './Icons';

const DOT: Record<LevelKey, string> = { brute: 'bg-brute', better: 'bg-better', optimal: 'bg-optimal' };
const RING: Record<LevelKey, string> = { brute: 'ring-brute', better: 'ring-better', optimal: 'ring-optimal' };
const TEXT: Record<LevelKey, string> = { brute: 'text-brute', better: 'text-better', optimal: 'text-optimal' };

interface Props {
  active: LevelKey;
  onSelect: (l: LevelKey) => void;
  complexity: Record<LevelKey, { time?: string; space?: string }>;
  done: Partial<Record<LevelKey, boolean>>;
  steps: Partial<Record<LevelKey, string>>;
  why?: { better?: string; optimal?: string };
}

/** The Brute → Better → Optimal switcher, drawn as a path with notes between stages. */
export function LevelPath({ active, onSelect, complexity, done, steps, why }: Props) {
  return (
    <div>
      <div className="relative grid grid-cols-3 gap-2" role="tablist" aria-label="Solution level">
        <div className="pointer-events-none absolute left-[16%] right-[16%] top-7 h-1 rounded-full bg-gradient-to-r from-brute via-better to-optimal opacity-40" aria-hidden="true" />
        {LEVELS.map((l) => {
          const isActive = l === active;
          return (
            <button
              key={l}
              type="button"
              role="tab"
              aria-selected={isActive}
              aria-label={`${LEVEL_LABEL[l]} solution${done[l] ? ' (watched)' : ''}: time ${complexity[l].time ?? 'unknown'}, space ${complexity[l].space ?? 'unknown'}`}
              onClick={() => onSelect(l)}
              className="group relative flex min-h-[44px] flex-col items-center gap-1 rounded-2xl px-1 pb-2 text-center"
            >
              <motion.span
                animate={{ scale: isActive ? 1.12 : 1 }}
                className={`relative z-10 flex h-14 w-14 items-center justify-center rounded-full text-white shadow-soft ${DOT[l]} ${isActive ? `ring-4 ring-offset-2 ring-offset-surface ${RING[l]}` : 'opacity-70 group-hover:opacity-100'}`}
              >
                {done[l] ? <CheckIcon size={22} /> : <span className="font-mono text-sm font-bold">{LEVELS.indexOf(l) + 1}</span>}
              </motion.span>
              <span className={`text-sm font-semibold ${isActive ? TEXT[l] : ''}`}>{LEVEL_LABEL[l]}</span>
              <span className="font-mono text-[11px] text-muted">
                {complexity[l].time ?? '–'}
                <span className="hidden sm:inline"> · {complexity[l].space ?? '–'}</span>
              </span>
              {steps[l] && <span className="font-mono text-[11px] text-muted">{steps[l]} steps</span>}
            </button>
          );
        })}
      </div>
      {(why?.better || why?.optimal) && (
        <div className="mt-2 grid gap-2 sm:grid-cols-2">
          {why?.better && (
            <p className={`rounded-xl border border-line px-3 py-2 text-xs ${active === 'better' ? 'bg-better/10' : 'bg-surface'}`}>
              <span className="font-semibold text-better">Why Better is faster: </span>
              <span className="text-muted">{why.better}</span>
            </p>
          )}
          {why?.optimal && (
            <p className={`rounded-xl border border-line px-3 py-2 text-xs ${active === 'optimal' ? 'bg-optimal/10' : 'bg-surface'}`}>
              <span className="font-semibold text-optimal">Why Optimal is faster: </span>
              <span className="text-muted">{why.optimal}</span>
            </p>
          )}
        </div>
      )}
    </div>
  );
}
