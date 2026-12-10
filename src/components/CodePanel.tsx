import { useEffect, useMemo, useRef, useState } from 'react';
import { solutionLineCount, TOKEN_CLASS, tokenize } from '../lib/pyHighlight';
import type { LevelKey } from '../lib/types';

type Tone = LevelKey | 'mine';
const ACTIVE: Record<Tone, string> = {
  brute: 'bg-brute/15 border-brute',
  better: 'bg-better/15 border-better',
  optimal: 'bg-optimal/15 border-optimal',
  mine: 'bg-brand/15 border-brand',
};
const HIT: Record<Tone, string> = { brute: 'text-brute', better: 'text-better', optimal: 'text-optimal', mine: 'text-brand' };

interface Props {
  compact?: boolean;
  /** Grow to fill the parent's height on large screens instead of a fixed max height. */
  fill?: boolean;
  code: string;
  level: Tone;
  line: number | null;
  hits: Map<number, number>;
  errorLine?: number | null;
  notes?: Record<string, string>;
}

export function CodePanel({ code, level, line, hits, errorLine, notes, compact = false, fill = false }: Props) {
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
    <div className={`flex flex-col overflow-hidden rounded-xl border border-line bg-surface ${fill ? 'xl:min-h-0 xl:flex-1' : ''}`}>
      <div ref={scrollRef} className={`${fill ? 'max-h-[360px] xl:max-h-none xl:min-h-0 xl:flex-1' : compact ? 'max-h-[300px]' : 'max-h-[460px]'} overflow-auto py-2 font-mono text-[13px] leading-6`} role="region" aria-label="Solution code">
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
                {/* Pinned to the right edge so the run count stays visible when a line is wider than the panel. */}
                <span className="sticky right-0 -mr-3 shrink-0 select-none bg-surface">
                  <span
                    className={`block w-12 pl-2 pr-3 text-right text-xs ${isError ? 'bg-hard/15' : active ? ACTIVE[level].split(' ')[0] : ''} ${count ? HIT[level] : ''}`}
                    aria-label={count ? `ran ${count} times` : undefined}
                  >
                    {count ? `×${count}` : ''}
                  </span>
                </span>
              </li>
            );
          })}
        </ol>
      </div>
      {solutionEnd < lines.length && (
        <button type="button" onClick={() => setShowHarness((s) => !s)} className="w-full shrink-0 border-t border-line px-3 py-2 text-left text-xs text-muted hover:bg-surface2">
          {showHarness ? 'Hide test cases' : `Show test cases (${lines.length - solutionEnd} lines)`}
        </button>
      )}
    </div>
  );
}
