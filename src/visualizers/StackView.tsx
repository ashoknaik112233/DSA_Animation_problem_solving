import { AnimatePresence, motion } from 'framer-motion';
import type { VarChange } from '../engine/diff';
import type { ListValue } from '../engine/layout';
import { repr } from '../engine/values';
import { Panel } from './Panel';

export function StackView({ name, value, mode, change }: { name: string; value: ListValue; mode: 'stack' | 'queue'; change?: VarChange }) {
  const items = value.items.map((v, i) => ({ v, i }));
  const popped = change?.popped ?? change?.poppedFront;
  if (mode === 'queue') {
    return (
      <Panel name={name} meta={`queue · ${items.length}`} changed={Boolean(change)}>
        <div className="flex items-center gap-1.5 overflow-x-auto">
          <span className="text-[10px] uppercase tracking-wider text-muted">front</span>
          <AnimatePresence initial={false}>
            {items.map(({ v, i }) => (
              <motion.div key={`${i}-${JSON.stringify(v)}`} layout initial={{ opacity: 0, x: 20 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0, x: -20 }} className="rounded-xl border border-line bg-surface px-3 py-2 font-mono text-sm">
                {repr(v, 20)}
              </motion.div>
            ))}
          </AnimatePresence>
          {items.length === 0 && <span className="font-mono text-sm text-muted">empty</span>}
          <span className="text-[10px] uppercase tracking-wider text-muted">back</span>
        </div>
      </Panel>
    );
  }
  return (
    <Panel name={name} meta={`stack · ${items.length}`} changed={Boolean(change)}>
      <div className="flex items-end gap-4">
        <div className="flex w-32 flex-col-reverse gap-1 rounded-b-2xl border-x-2 border-b-2 border-line p-1.5" style={{ minHeight: 56 }}>
          <AnimatePresence initial={false}>
            {items.map(({ v, i }) => (
              <motion.div
                key={`${i}-${JSON.stringify(v)}`}
                layout
                initial={{ opacity: 0, y: -24 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -24 }}
                className={`rounded-lg border px-2 py-1.5 text-center font-mono text-sm ${i === items.length - 1 ? 'border-brand bg-brand/10' : 'border-line bg-surface'}`}
              >
                {repr(v, 14)}
              </motion.div>
            ))}
          </AnimatePresence>
          {items.length === 0 && <span className="py-2 text-center font-mono text-xs text-muted">empty</span>}
        </div>
        <div className="text-xs text-muted">
          <p>↑ top</p>
          {popped && popped.length > 0 && <p className="mt-1 font-mono text-brute">popped {popped.map((v) => repr(v, 10)).join(', ')}</p>}
        </div>
      </div>
    </Panel>
  );
}
