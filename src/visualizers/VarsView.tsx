import type { VarChange } from '../engine/diff';
import { POINTER_NAMES } from '../engine/explain';
import type { Locals } from '../engine/types';
import { repr } from '../engine/values';
import { pointerText } from './colors';

export function VarsView({ names, locals, changes, stepKey }: { names: string[]; locals: Locals; changes: Record<string, VarChange>; stepKey: number }) {
  return (
    <section className="rounded-2xl border border-line bg-bg/60 p-3" aria-label="Variables">
      <h4 className="mb-2 text-xs font-semibold uppercase tracking-wider text-muted">Variables</h4>
      <dl className="grid grid-cols-[repeat(auto-fill,minmax(120px,1fr))] gap-1.5">
        {names.map((n) => {
          const hot = Boolean(changes[n]);
          return (
            <div
              key={`${n}-${hot ? stepKey : 0}`}
              className={`min-w-0 rounded-xl border px-2.5 py-1.5 ${hot ? 'animate-flash border-brand' : 'border-line bg-surface'}`}
            >
              <dt className={`truncate font-mono text-xs ${POINTER_NAMES.has(n) ? `font-semibold ${pointerText(n)}` : 'text-muted'}`}>{n}</dt>
              <dd className="truncate font-mono text-sm" title={repr(locals[n], 400)}>{repr(locals[n], 40)}</dd>
            </div>
          );
        })}
      </dl>
    </section>
  );
}
