import { useMemo, useState } from 'react';
import { EyeIcon, LockIcon } from './Icons';
import { Markdown, splitSections } from './Markdown';

interface Hint {
  title: string;
  body: string;
}

/**
 * Hints shown before the full answer, from least to most revealing. They are
 * taken from text every problem already has: its pattern name, then the
 * brute-force idea, then the key insight (the answer's "Intuition").
 */
export function buildHints(answer: string, pattern?: string): Hint[] {
  const sections = splitSections(answer);
  const find = (prefix: string) => sections.find((s) => s.heading.toLowerCase().startsWith(prefix))?.body.trim();
  const hints: Hint[] = [];
  if (pattern) hints.push({ title: 'The pattern', body: `This problem is solved with **${pattern}**.` });
  const brute = find('brute force');
  if (brute) hints.push({ title: 'A first approach', body: brute });
  const intuition = find('intuition');
  if (intuition) hints.push({ title: 'The key insight', body: intuition });
  return hints;
}

export function HintLadder({ answer, pattern, onReveal }: { answer: string; pattern?: string; onReveal: () => void }) {
  const hints = useMemo(() => buildHints(answer, pattern), [answer, pattern]);
  const [shown, setShown] = useState(0);
  const next = hints[shown];

  return (
    <div className="flex flex-col gap-4">
      <div className="flex items-center gap-3">
        <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl border border-line bg-surface2 text-muted">
          <LockIcon size={18} />
        </span>
        <div>
          <p className="font-semibold">The answer is hidden</p>
          <p className="text-sm text-muted">Stuck? Take one hint at a time before opening the full answer.</p>
        </div>
      </div>

      {hints.length > 0 && (
        <ol className="space-y-2" aria-label="Hints">
          {hints.map((h, i) => {
            const open = i < shown;
            return (
              <li key={h.title} className={`rounded-xl border p-3 transition-colors ${open ? 'border-brand/40 bg-brand/5' : 'border-line bg-surface2/30'}`}>
                <p className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider">
                  <span className={`flex h-5 w-5 items-center justify-center rounded-full font-mono text-[10px] ${open ? 'bg-brand text-white' : 'border border-line text-muted'}`}>
                    {i + 1}
                  </span>
                  <span className={open ? 'text-brand' : 'text-muted'}>
                    Hint {i + 1}: {h.title}
                  </span>
                </p>
                {open && (
                  <div className="mt-1 text-sm [&_p]:my-1.5">
                    <Markdown>{h.body}</Markdown>
                  </div>
                )}
              </li>
            );
          })}
        </ol>
      )}

      <div className="flex flex-wrap gap-2">
        {next && (
          <button type="button" className="btn-ghost" onClick={() => setShown((n) => n + 1)}>
            Show hint {shown + 1}
          </button>
        )}
        <button type="button" className={next ? 'btn-ghost' : 'btn-solid'} onClick={onReveal}>
          <EyeIcon size={16} /> Show full answer
        </button>
      </div>
    </div>
  );
}
