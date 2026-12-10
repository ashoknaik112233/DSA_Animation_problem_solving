import { motion } from 'framer-motion';
import type { VarChange } from '../engine/diff';
import type { ListValue, Pointer, StrValue } from '../engine/layout';
import type { PyValue } from '../engine/types';
import { cellText } from '../engine/values';
import { pointerBadge } from './colors';
import { Panel } from './Panel';

interface Props {
  name: string;
  value: ListValue | StrValue;
  pointers: Pointer[];
  range: [number, number] | null;
  change?: VarChange;
  stepKey: number;
}

export function ArrayView({ name, value, pointers, range, change, stepKey }: Props) {
  const items: PyValue[] = value.k === 'str' ? [...value.v].map((ch) => ({ k: 'str', v: ch })) : value.items;
  const changed = new Set(change?.indices ?? []);
  if (change?.appended && value.k === 'list') change.appended.forEach((_, i) => changed.add(value.items.length - 1 - i));
  const meta = value.k === 'str' ? `str · ${value.v.length}` : `${value.py} · ${value.items.length + (value.more ?? 0)}`;
  const byIndex = new Map<number, string[]>();
  for (const p of pointers) byIndex.set(p.index, [...(byIndex.get(p.index) ?? []), p.name]);
  const maxStack = Math.max(0, ...[...byIndex.values()].map((v) => v.length));

  return (
    <Panel name={name} meta={meta} changed={Boolean(change)}>
      <div className="overflow-x-auto pb-1">
        <div className="inline-flex gap-1 sm:gap-1.5" style={{ paddingTop: maxStack ? maxStack * 22 + 4 : 0 }} role="list">
          {items.map((item, i) => {
            const inRange = range !== null && i >= range[0] && i <= range[1];
            const ptrs = byIndex.get(i) ?? [];
            return (
              <div key={i} className="relative flex flex-col items-center" role="listitem" aria-label={`${name}[${i}] = ${cellText(item)}${ptrs.length ? `, pointers ${ptrs.join(', ')}` : ''}`}>
                <div className="absolute bottom-full mb-1 flex flex-col-reverse items-center gap-0.5">
                  {ptrs.map((p) => (
                    <motion.span
                      key={p}
                      layoutId={`${name}-ptr-${p}`}
                      transition={{ type: 'spring', stiffness: 500, damping: 35 }}
                      className={`rounded-md px-1.5 py-px font-mono text-[11px] font-semibold leading-4 ${pointerBadge(p)}`}
                    >
                      {p}
                    </motion.span>
                  ))}
                </div>
                <div
                  key={changed.has(i) ? `c-${stepKey}` : 'same'}
                  className={`flex h-9 min-w-[34px] items-center justify-center rounded-lg border px-1.5 font-mono text-[13px] transition-colors sm:h-10 sm:min-w-[40px] sm:rounded-xl sm:px-2 sm:text-sm ${
                    changed.has(i) ? 'animate-flash border-brand' : inRange ? 'border-brand/60 bg-brand/10' : 'border-line bg-surface'
                  }`}
                >
                  {cellText(item)}
                </div>
                <span className="mt-0.5 font-mono text-[10px] text-muted">{i}</span>
              </div>
            );
          })}
          {value.k === 'list' && value.more ? <span className="self-center px-2 text-xs text-muted">+{value.more} more</span> : null}
          {value.k === 'str' && value.more ? <span className="self-center px-2 text-xs text-muted">+{value.more} more</span> : null}
        </div>
      </div>
    </Panel>
  );
}
