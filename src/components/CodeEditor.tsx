import { useMemo, useRef } from 'react';
import { TOKEN_CLASS, tokenize } from '../lib/pyHighlight';

interface Props {
  value: string;
  onChange: (v: string) => void;
  onRun?: () => void;
  errorLine?: number | null;
  label?: string;
}

const INDENT = '    ';

/** Insert text at the caret while keeping the browser's undo history when possible. */
function insert(el: HTMLTextAreaElement, text: string, onChange: (v: string) => void) {
  el.focus();
  const ok = typeof document.execCommand === 'function' && document.execCommand('insertText', false, text);
  if (!ok) {
    const { selectionStart: s, selectionEnd: e, value } = el;
    const next = value.slice(0, s) + text + value.slice(e);
    onChange(next);
    requestAnimationFrame(() => el.setSelectionRange(s + text.length, s + text.length));
  }
}

/**
 * A small Python editor: a transparent textarea laid over highlighted code.
 * Tab indents, Shift+Tab dedents, Enter keeps the indentation (and adds one
 * level after a colon), Ctrl/Cmd+Enter runs.
 */
export function CodeEditor({ value, onChange, onRun, errorLine, label = 'Your code' }: Props) {
  const ref = useRef<HTMLTextAreaElement>(null);
  const lines = useMemo(() => value.split('\n'), [value]);
  const longest = useMemo(() => lines.reduce((m, l) => Math.max(m, l.length), 0), [lines]);

  const onKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    const el = e.currentTarget;
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) {
      e.preventDefault();
      onRun?.();
      return;
    }
    if (e.key === 'Tab' && !e.altKey && !e.ctrlKey && !e.metaKey) {
      const { selectionStart: s, selectionEnd: end, value: v } = el;
      const lineStart = v.lastIndexOf('\n', s - 1) + 1;
      const multi = v.slice(s, end).includes('\n');
      if (!e.shiftKey && !multi) {
        e.preventDefault();
        insert(el, INDENT, onChange);
        return;
      }
      // Indent or dedent every selected line.
      e.preventDefault();
      const blockEnd = end > s && v[end - 1] === '\n' ? end - 1 : end;
      const block = v.slice(lineStart, blockEnd);
      const changed = block
        .split('\n')
        .map((l) => (e.shiftKey ? l.replace(/^ {1,4}/, '') : INDENT + l))
        .join('\n');
      el.setSelectionRange(lineStart, blockEnd);
      insert(el, changed, onChange);
      requestAnimationFrame(() => el.setSelectionRange(lineStart, lineStart + changed.length));
      return;
    }
    if (e.key === 'Enter' && !e.shiftKey && !e.altKey) {
      const { selectionStart: s, value: v } = el;
      const lineStart = v.lastIndexOf('\n', s - 1) + 1;
      const current = v.slice(lineStart, s);
      const indent = /^\s*/.exec(current)?.[0] ?? '';
      const extra = /:\s*(#.*)?$/.test(current) ? INDENT : '';
      e.preventDefault();
      insert(el, `\n${indent}${extra}`, onChange);
      return;
    }
    if (e.key === 'Backspace' && el.selectionStart === el.selectionEnd) {
      const { selectionStart: s, value: v } = el;
      const lineStart = v.lastIndexOf('\n', s - 1) + 1;
      const before = v.slice(lineStart, s);
      if (before.length > 0 && /^ +$/.test(before)) {
        e.preventDefault();
        const remove = before.length % 4 || 4;
        el.setSelectionRange(s - remove, s);
        insert(el, '', onChange);
      }
    }
  };

  return (
    <div className="flex flex-col overflow-hidden rounded-xl border border-line bg-surface focus-within:border-brand/60 xl:min-h-0 xl:flex-1">
      <div className="max-h-[420px] min-h-[260px] overflow-auto py-2 xl:max-h-none xl:min-h-0 xl:flex-1">
        <div className="relative flex min-w-max font-mono text-[13px] leading-6">
          <ol className="w-10 shrink-0 select-none pr-3 text-right text-muted/70" aria-hidden="true">
            {lines.map((_, i) => (
              <li key={i} className={i + 1 === errorLine ? 'bg-hard/20 text-hard' : ''}>
                {i + 1}
              </li>
            ))}
          </ol>
          <div className="relative flex-1">
            <pre className="pointer-events-none whitespace-pre pr-6" aria-hidden="true">
              {lines.map((text, i) => (
                <div key={i} className={i + 1 === errorLine ? '-ml-1 bg-hard/15 pl-1' : ''}>
                  {text ? (
                    tokenize(text).map((t, k) => (
                      <span key={k} className={TOKEN_CLASS[t.kind]}>
                        {t.text}
                      </span>
                    ))
                  ) : (
                    ' '
                  )}
                </div>
              ))}
            </pre>
            <textarea
              ref={ref}
              value={value}
              onChange={(e) => onChange(e.target.value)}
              onKeyDown={onKeyDown}
              spellCheck={false}
              autoCapitalize="off"
              autoComplete="off"
              autoCorrect="off"
              wrap="off"
              aria-label={label}
              className="absolute inset-0 m-0 h-full resize-none overflow-hidden whitespace-pre border-0 bg-transparent p-0 pr-6 font-mono text-[13px] leading-6 text-transparent caret-ink outline-none selection:bg-brand/30"
              style={{ minWidth: `calc(${longest + 2}ch + 1.5rem)` }}
            />
          </div>
        </div>
      </div>
    </div>
  );
}
