import { useEffect, useMemo, useRef, useState } from 'react';
import { solutionLineCount, TOKEN_CLASS, tokenize } from '../lib/pyHighlight';
import type { LevelKey } from '../lib/types';

const ACTIVE: Record<LevelKey, string> = {
  brute: 'bg-brute/15 border-brute',
  better: 'bg-better/15 border-better',
  optimal: 'bg-optimal/15 border-optimal',
};
const HIT: Record<LevelKey, string> = { brute: 'text-brute', better: 'text-better', optimal: 'text-optimal' };

interface Props {
  compact?: boolean;
  code: string;
  level: LevelKey;
  line: number | null;
  hits: Map<number, number>;
  errorLine?: number | null;
  notes?: Record<string, string>;
}

export function CodePanel({ code, level, line, hits, errorLine, notes, compact = false }: Props) {
  const lines = useMemo(() => code.replace(/\s+$/, '').split('\n'), [code]);
  const solutionEnd = useMemo(() => solutionLineCount(lines), [lines]);
  const [showHarness, setShowHarness] = useState(false);
  const shown = showHarness ? lines.length : solutionEnd;
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const box = scrollRef.current;
    const el = box?.querySelector<HTMLElement>(`[data-line="${line}"]`);
    if (!box || !el) return;
    const top = el.offsetTop - box.offsetTop;
    if (top < box.scrollTop + 8 || top + el.offsetHeight > box.scrollTop + box.clientHeight - 8) {
      box.scrollTo({ top: Math.max(0, top - box.clientHeight / 3), behavior: 'smooth' });
    }
  }, [line]);

  return (
    <div className="overflow-hidden rounded-2xl border border-line bg-surface">
      <div ref={scrollRef} className={`${compact ? 'max-h-[300px]' : 'max-h-[460px]'} overflow-auto py-2 font-mono text-[13px] leading-6`} role="region" aria-label="Solution code">
        <ol className="min-w-max">
          {lines.slice(0, shown).map((text, i) => {
            const n = i + 1;
            const active = n === line;
            const count = hits.get(n) ?? 0;
            const isError = n === errorLine;
            const note = notes?.[String(n)];
            return (
              <li
                key={n}
                data-line={n}
                aria-current={active ? 'step' : undefined}
                title={note}
                className={`flex border-l-[3px] pr-3 transition-colors duration-150 ${
                  isError ? 'border-hard bg-hard/15' : active ? ACTIVE[level] : 'border-transparent'
                } ${n > solutionEnd ? 'opacity-60' : ''}`}
              >
                <span className="w-10 shrink-0 select-none pr-3 text-right text-muted/70">{n}</span>
                <code className="flex-1 whitespace-pre">
                  {tokenize(text).map((t, k) => (
                    <span key={k} className={TOKEN_CLASS[t.kind]}>
                      {t.text}
                    </span>
                  ))}
                  {note && <span className="ml-2 select-none text-[11px] text-muted/60" aria-hidden="true">◆</span>}
                </code>
                <span className={`w-12 shrink-0 select-none pl-2 text-right text-xs ${count ? HIT[level] : ''}`} aria-label={count ? `ran ${count} times` : undefined}>
                  {count ? `×${count}` : ''}
                </span>
              </li>
            );
          })}
        </ol>
      </div>
      {solutionEnd < lines.length && (
        <button type="button" onClick={() => setShowHarness((s) => !s)} className="w-full border-t border-line px-3 py-2 text-left text-xs text-muted hover:bg-surface2">
          {showHarness ? 'Hide test cases' : `Show test cases (${lines.length - solutionEnd} lines)`}
        </button>
      )}
    </div>
  );
}
