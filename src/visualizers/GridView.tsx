import type { VarChange } from '../engine/diff';
import type { ListValue } from '../engine/layout';
import type { PyValue } from '../engine/types';
import { cellText, same } from '../engine/values';
import { Panel } from './Panel';

export function GridView({ name, value, cell, change, stepKey }: { name: string; value: ListValue; cell: [number, number] | null; change?: VarChange; stepKey: number }) {
  const before = change?.before?.k === 'list' ? change.before : null;
  const rows = value.items.map((r) => (r.k === 'list' ? r.items : [r]));
  const prevCell = (ri: number, ci: number): PyValue | undefined => {
    const row = before?.items[ri];
    return row?.k === 'list' ? row.items[ci] : undefined;
  };
  const cols = Math.max(...rows.map((r) => r.length));
  return (
    <Panel name={name} meta={`grid · ${rows.length}×${cols}`} changed={Boolean(change)}>
      <div className="overflow-x-auto">
        <table className="border-separate border-spacing-1 font-mono text-sm">
          <thead>
            <tr>
              <th />
              {Array.from({ length: cols }, (_, c) => (
                <th key={c} className="text-[10px] font-normal text-muted">{c}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {rows.map((row, ri) => (
              <tr key={ri}>
                <th className="pr-1 text-[10px] font-normal text-muted">{ri}</th>
                {row.map((v, ci) => {
                  const hot = before !== null && !same(prevCell(ri, ci), v);
                  const focus = cell !== null && cell[0] === ri && cell[1] === ci;
                  return (
                    <td
                      key={`${ci}-${hot ? stepKey : 0}`}
                      className={`h-9 min-w-[36px] rounded-lg border px-2 text-center ${hot ? 'animate-flash border-brand' : focus ? 'border-brand bg-brand/10' : 'border-line bg-surface'}`}
                    >
                      {cellText(v)}
                    </td>
                  );
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </Panel>
  );
}
