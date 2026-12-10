import type { ProblemProgress } from '../lib/progress';
import { LEVELS, LEVEL_LABEL, LEVEL_SHORT, type LevelKey } from '../lib/types';

const filled: Record<LevelKey, string> = {
  brute: 'bg-brute text-white border-brute',
  better: 'bg-better text-white border-better',
  optimal: 'bg-optimal text-white border-optimal',
};
const empty: Record<LevelKey, string> = {
  brute: 'border-brute/40 text-brute/70',
  better: 'border-better/40 text-better/70',
  optimal: 'border-optimal/40 text-optimal/70',
};

export function LevelBadges({ progress, size = 'sm' }: { progress?: ProblemProgress; size?: 'sm' | 'md' }) {
  const dim = size === 'sm' ? 'h-5 w-5 text-[10px]' : 'h-7 w-7 text-xs';
  const done = LEVELS.filter((l) => progress?.levels[l]).map((l) => LEVEL_LABEL[l]);
  return (
    <span className="inline-flex gap-1" aria-label={done.length ? `Levels watched: ${done.join(', ')}` : 'No levels watched yet'} role="img">
      {LEVELS.map((l) => (
        <span key={l} className={`inline-flex ${dim} items-center justify-center rounded-md border font-mono font-semibold ${progress?.levels[l] ? filled[l] : empty[l]}`} aria-hidden="true">
          {LEVEL_SHORT[l]}
        </span>
      ))}
    </span>
  );
}
