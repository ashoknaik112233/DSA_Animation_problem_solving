import type { Difficulty as D } from '../lib/types';

const cls: Record<D, string> = { Easy: 'bg-easy', Medium: 'bg-medium', Hard: 'bg-hard' };
const text: Record<D, string> = { Easy: 'text-easy', Medium: 'text-medium', Hard: 'text-hard' };

export function DifficultyDot({ difficulty, showLabel = false }: { difficulty: D; showLabel?: boolean }) {
  return (
    <span className={`inline-flex items-center gap-1.5 text-xs font-medium ${text[difficulty]}`}>
      <span className={`h-2 w-2 rounded-full ${cls[difficulty]}`} aria-hidden="true" />
      {showLabel ? difficulty : <span className="sr-only">{difficulty}</span>}
    </span>
  );
}
