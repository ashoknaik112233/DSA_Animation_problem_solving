import { AnimatePresence, motion } from 'framer-motion';
import type { VarChange } from '../engine/diff';
import type { PyValue } from '../engine/types';
import { repr } from '../engine/values';
import { Panel } from './Panel';

interface Props {
  name: string;
  value: PyValue & { k: 'dict' | 'set' };
  change?: VarChange;
  stepKey: number;
}

export function MapView({ name, value, change, stepKey }: Props) {
  const hot = new Set<string>([
    ...(change?.keys ?? []).map((e) => JSON.stringify(e.key)),
    ...(change?.added ?? []).map((v) => JSON.stringify(v)),
  ]);
  const size = (value.k === 'dict' ? value.entries.length : value.items.length) + (value.more ?? 0);
  const entries: [PyValue, PyValue | null][] = value.k === 'dict' ? value.entries : value.items.map((v) => [v, null]);
  return (
    <Panel name={name} meta={`${value.py} · ${size}`} changed={Boolean(change)}>
      {entries.length === 0 ? (
        <p className="font-mono text-sm text-muted">{value.k === 'set' ? 'set()' : '{}'} empty</p>
      ) : (
        <div className="flex flex-wrap gap-1.5">
          <AnimatePresence initial={false}>
            {entries.map(([k, v]) => {
              const id = JSON.stringify(k);
              const isHot = hot.has(id);
              return (
                <motion.div
                  key={id}
                  layout
                  initial={{ opacity: 0, scale: 0.6 }}
                  animate={{ opacity: 1, scale: 1 }}
                  exit={{ opacity: 0, scale: 0.6 }}
                  className={`inline-flex items-center overflow-hidden rounded-xl border font-mono text-sm ${isHot ? 'border-brand' : 'border-line'}`}
                >
                  <span key={isHot ? `h-${stepKey}` : 'n'} className={`px-2 py-1 ${isHot ? 'animate-flash' : 'bg-surface'}`}>
                    {repr(k, 24)}
                  </span>
                  {v !== null && (
                    <>
                      <span className="bg-surface2 px-1 text-muted" aria-hidden="true">→</span>
                      <span className="bg-surface2 px-2 py-1">{repr(v, 40)}</span>
                    </>
                  )}
                </motion.div>
              );
            })}
          </AnimatePresence>
          {value.more ? <span className="self-center text-xs text-muted">+{value.more} more</span> : null}
        </div>
      )}
    </Panel>
  );
}
