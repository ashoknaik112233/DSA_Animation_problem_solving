import { AnimatePresence, motion } from 'framer-motion';
import { useEffect, useMemo, useRef, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useIndex } from '../hooks/useIndex';
import { allPatterns, scoreProblem, scoreText, scoreTopic } from '../lib/search';
import { DifficultyDot } from './Difficulty';
import { SearchIcon } from './Icons';

interface Item {
  key: string;
  kind: 'Problem' | 'Topic' | 'Pattern';
  label: string;
  hint: string;
  to: string;
  difficulty?: 'Easy' | 'Medium' | 'Hard';
}

export function SearchPalette({ open, onClose }: { open: boolean; onClose: () => void }) {
  const { problems, topics } = useIndex();
  const [query, setQuery] = useState('');
  const [active, setActive] = useState(0);
  const inputRef = useRef<HTMLInputElement>(null);
  const listRef = useRef<HTMLDivElement>(null);
  const navigate = useNavigate();

  useEffect(() => {
    if (open) {
      setQuery('');
      setActive(0);
      requestAnimationFrame(() => inputRef.current?.focus());
    }
  }, [open]);

  const items = useMemo<Item[]>(() => {
    const q = query.trim();
    const probs = problems
      .map((p) => ({ p, s: q ? scoreProblem(q, p) : p.hasContent ? 10 : 0 }))
      .filter((x) => x.s > 0)
      .sort((a, b) => b.s - a.s || a.p.id - b.p.id)
      .slice(0, q ? 8 : 6)
      .map<Item>(({ p }) => ({
        key: `p-${p.slug}`,
        kind: 'Problem',
        label: `${p.id}. ${p.title}`,
        hint: p.hasContent ? (p.pattern ?? '') : 'Coming soon',
        to: `/problem/${p.slug}`,
        difficulty: p.difficulty,
      }));
    const tops = topics
      .map((t) => ({ t, s: q ? scoreTopic(q, t) : 0 }))
      .filter((x) => x.s > 0)
      .sort((a, b) => b.s - a.s)
      .slice(0, 4)
      .map<Item>(({ t }) => ({ key: `t-${t.slug}`, kind: 'Topic', label: t.name, hint: `${t.count} problems`, to: `/topic/${t.slug}` }));
    const pats = allPatterns(problems)
      .map((p) => ({ p, s: q ? scoreText(q, p.name) : 0 }))
      .filter((x) => x.s > 0)
      .sort((a, b) => b.s - a.s)
      .slice(0, 4)
      .map<Item>(({ p }) => ({
        key: `pat-${p.name}`,
        kind: 'Pattern',
        label: p.name,
        hint: `${p.count} problem${p.count === 1 ? '' : 's'}`,
        to: `/problems?pattern=${encodeURIComponent(p.name)}`,
      }));
    return [...tops, ...probs, ...pats];
  }, [query, problems, topics]);

  useEffect(() => setActive(0), [query]);

  useEffect(() => {
    listRef.current?.querySelector<HTMLElement>(`[data-index="${active}"]`)?.scrollIntoView({ block: 'nearest' });
  }, [active]);

  const go = (item: Item | undefined) => {
    if (!item) return;
    onClose();
    navigate(item.to);
  };

  const onKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      setActive((a) => Math.min(items.length - 1, a + 1));
    } else if (e.key === 'ArrowUp') {
      e.preventDefault();
      setActive((a) => Math.max(0, a - 1));
    } else if (e.key === 'Enter') {
      e.preventDefault();
      go(items[active]);
    } else if (e.key === 'Escape') {
      e.preventDefault();
      onClose();
    }
  };

  let lastKind = '';
  return (
    <AnimatePresence>
      {open && (
        <motion.div
          className="fixed inset-0 z-50 flex items-start justify-center bg-black/50 p-3 pt-[10vh] backdrop-blur-sm"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          onMouseDown={(e) => e.target === e.currentTarget && onClose()}
        >
          <motion.div
            role="dialog"
            aria-modal="true"
            aria-label="Search problems, topics and patterns"
            className="card w-full max-w-xl overflow-hidden"
            initial={{ y: -12, scale: 0.98 }}
            animate={{ y: 0, scale: 1 }}
            exit={{ y: -12, scale: 0.98 }}
            onKeyDown={onKeyDown}
          >
            <div className="flex items-center gap-3 border-b border-line px-4">
              <SearchIcon className="text-muted" />
              <input
                ref={inputRef}
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Search by name, number, topic or pattern…"
                className="h-14 w-full bg-transparent text-base outline-none placeholder:text-muted"
                aria-label="Search"
                role="combobox"
                aria-expanded="true"
                aria-controls="search-results"
                aria-activedescendant={items[active] ? `sr-${active}` : undefined}
              />
              <kbd className="hidden rounded-md border border-line px-1.5 py-0.5 font-mono text-[11px] text-muted sm:block">Esc</kbd>
            </div>
            <div ref={listRef} id="search-results" role="listbox" className="max-h-[60vh] overflow-y-auto p-2">
              {items.length === 0 && <p className="p-6 text-center text-sm text-muted">No matches for “{query}”.</p>}
              {items.map((item, i) => {
                const header = item.kind !== lastKind ? item.kind : null;
                lastKind = item.kind;
                return (
                  <div key={item.key}>
                    {header && <div className="px-3 pb-1 pt-3 text-[11px] font-semibold uppercase tracking-wider text-muted">{header}s</div>}
                    <button
                      id={`sr-${i}`}
                      data-index={i}
                      role="option"
                      aria-selected={i === active}
                      type="button"
                      onMouseMove={() => setActive(i)}
                      onClick={() => go(item)}
                      className={`flex min-h-[44px] w-full items-center gap-3 rounded-xl px-3 text-left text-sm ${i === active ? 'bg-surface2' : ''}`}
                    >
                      {item.difficulty && <DifficultyDot difficulty={item.difficulty} />}
                      <span className="flex-1 truncate font-medium">{item.label}</span>
                      <span className="truncate text-xs text-muted">{item.hint}</span>
                    </button>
                  </div>
                );
              })}
            </div>
            <div className="hidden items-center gap-4 border-t border-line px-4 py-2 text-[11px] text-muted sm:flex">
              <span>↑↓ to move</span>
              <span>Enter to open</span>
              <span>Ctrl K to toggle</span>
            </div>
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
