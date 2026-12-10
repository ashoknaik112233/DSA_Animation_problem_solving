import { useWindowVirtualizer } from '@tanstack/react-virtual';
import { useDeferredValue, useLayoutEffect, useMemo, useRef, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { DifficultyDot } from '../components/Difficulty';
import { BookmarkIcon, CheckIcon, SearchIcon } from '../components/Icons';
import { LevelBadges } from '../components/LevelBadges';
import { useDocumentMeta } from '../hooks/useDocumentMeta';
import { useIndex } from '../hooks/useIndex';
import { useProgress } from '../hooks/useProgress';
import { isSolved, levelCount } from '../lib/progress';
import { scoreProblem } from '../lib/search';
import type { ProblemSummary } from '../lib/types';

const DIFF_RANK = { Easy: 0, Medium: 1, Hard: 2 } as const;
type Sort = 'id' | 'title' | 'difficulty' | 'acceptance' | 'relevance';
type Status = 'all' | 'solved' | 'unsolved' | 'started' | 'bookmarked';

const ROW = 64;

export default function Problems() {
  useDocumentMeta('All problems', 'Search and filter every classic algorithm problem by difficulty, topic, pattern and progress.');
  const { problems, topics, loading } = useIndex();
  const progress = useProgress();
  const [params, setParams] = useSearchParams();
  const q = params.get('q') ?? '';
  const [query, setQuery] = useState(q);
  const deferred = useDeferredValue(query);
  const difficulty = params.get('difficulty') ?? 'all';
  const topic = params.get('topic') ?? 'all';
  const status = (params.get('status') ?? 'all') as Status;
  const pattern = params.get('pattern') ?? '';
  const animated = params.get('animated') === '1';
  const sort = (params.get('sort') ?? (q ? 'relevance' : 'id')) as Sort;

  const set = (key: string, value: string | null) => {
    const next = new URLSearchParams(params);
    if (value === null || value === '' || value === 'all') next.delete(key);
    else next.set(key, value);
    setParams(next, { replace: true });
  };

  const rows = useMemo(() => {
    const term = deferred.trim();
    let list: { p: ProblemSummary; s: number }[] = problems.map((p) => ({ p, s: term ? scoreProblem(term, p) : 1 }));
    list = list.filter(({ p, s }) => {
      if (!s) return false;
      if (difficulty !== 'all' && p.difficulty !== difficulty) return false;
      if (topic !== 'all' && !p.topics.includes(topic)) return false;
      if (pattern && p.pattern !== pattern) return false;
      if (animated && !p.hasAnimation) return false;
      const pr = progress[p.slug];
      if (status === 'solved' && !isSolved(pr)) return false;
      if (status === 'unsolved' && isSolved(pr)) return false;
      if (status === 'started' && !(levelCount(pr) > 0 && !isSolved(pr))) return false;
      if (status === 'bookmarked' && !pr?.bookmarked) return false;
      return true;
    });
    const by: Record<Sort, (a: { p: ProblemSummary; s: number }, b: { p: ProblemSummary; s: number }) => number> = {
      id: (a, b) => a.p.id - b.p.id,
      title: (a, b) => a.p.title.localeCompare(b.p.title),
      difficulty: (a, b) => DIFF_RANK[a.p.difficulty] - DIFF_RANK[b.p.difficulty] || a.p.id - b.p.id,
      acceptance: (a, b) => (b.p.acRate ?? -1) - (a.p.acRate ?? -1) || a.p.id - b.p.id,
      relevance: (a, b) => b.s - a.s || a.p.id - b.p.id,
    };
    return list.sort(by[sort]).map((x) => x.p);
  }, [problems, deferred, difficulty, topic, pattern, animated, status, sort, progress]);

  const listRef = useRef<HTMLDivElement>(null);
  const [offset, setOffset] = useState(0);
  useLayoutEffect(() => {
    setOffset(listRef.current?.offsetTop ?? 0);
  }, [loading]);
  const virtualizer = useWindowVirtualizer({ count: rows.length, estimateSize: () => ROW, overscan: 12, scrollMargin: offset });
  const topicName = (slug: string) => topics.find((t) => t.slug === slug)?.name ?? slug;
  const ready = problems.filter((p) => p.hasContent).length;

  const select = 'min-h-[44px] rounded-2xl border border-line bg-surface px-3 text-sm focus:border-brand focus:outline-none';

  return (
    <div className="mx-auto max-w-6xl px-4 pb-20 pt-8 sm:px-5">
      <header className="mb-6">
        <h1 className="text-3xl font-bold tracking-tight">All problems</h1>
        <p className="text-muted">
          {problems.length.toLocaleString()} problems · {ready} fully explained and animated · the rest are listed and coming soon
        </p>
      </header>

      <div className="card sticky top-[72px] z-20 mb-4 flex flex-col gap-3 p-3 sm:p-4">
        <label className="relative block">
          <span className="sr-only">Search problems</span>
          <SearchIcon className="pointer-events-none absolute left-4 top-1/2 -translate-y-1/2 text-muted" size={18} />
          <input
            className="input pl-11"
            value={query}
            placeholder="Search by title, number or pattern…"
            onChange={(e) => {
              setQuery(e.target.value);
              const next = new URLSearchParams(params);
              if (e.target.value) next.set('q', e.target.value);
              else next.delete('q');
              setParams(next, { replace: true });
            }}
          />
        </label>
        <div className="grid grid-cols-2 gap-2 sm:flex sm:flex-wrap sm:items-center">
          <select aria-label="Difficulty" className={select} value={difficulty} onChange={(e) => set('difficulty', e.target.value)}>
            <option value="all">Any difficulty</option>
            <option>Easy</option>
            <option>Medium</option>
            <option>Hard</option>
          </select>
          <select aria-label="Topic" className={select} value={topic} onChange={(e) => set('topic', e.target.value)}>
            <option value="all">Any topic</option>
            {topics.map((t) => (
              <option key={t.slug} value={t.slug}>{t.name}</option>
            ))}
          </select>
          <select aria-label="Status" className={select} value={status} onChange={(e) => set('status', e.target.value)}>
            <option value="all">Any status</option>
            <option value="solved">Solved</option>
            <option value="started">In progress</option>
            <option value="unsolved">Not solved</option>
            <option value="bookmarked">Bookmarked</option>
          </select>
          <select aria-label="Sort by" className={select} value={sort} onChange={(e) => set('sort', e.target.value)}>
            <option value="id">Sort: number</option>
            <option value="title">Sort: title</option>
            <option value="difficulty">Sort: difficulty</option>
            <option value="acceptance">Sort: acceptance</option>
            {deferred && <option value="relevance">Sort: best match</option>}
          </select>
          <label className="col-span-2 inline-flex min-h-[44px] cursor-pointer items-center gap-2 rounded-2xl border border-line px-3 text-sm sm:col-span-1">
            <input type="checkbox" className="h-4 w-4 accent-[rgb(var(--brand))]" checked={animated} onChange={(e) => set('animated', e.target.checked ? '1' : null)} />
            Has animation
          </label>
          {pattern && (
            <button type="button" className="chip min-h-[32px] border-brand text-brand" onClick={() => set('pattern', null)}>
              Pattern: {pattern} ✕
            </button>
          )}
          <span className="col-span-2 text-sm text-muted sm:ml-auto" aria-live="polite">
            {rows.length.toLocaleString()} shown
          </span>
        </div>
      </div>

      {loading ? (
        <p className="p-8 text-center text-muted">Loading…</p>
      ) : rows.length === 0 ? (
        <p className="card p-8 text-center text-muted">No problems match. Try clearing a filter.</p>
      ) : (
        <div ref={listRef} className="card relative overflow-hidden" style={{ height: virtualizer.getTotalSize() }} role="list" aria-label="Problems">
          {virtualizer.getVirtualItems().map((v) => {
            const p = rows[v.index];
            const pr = progress[p.slug];
            const solved = isSolved(pr);
            return (
              <div
                key={p.slug}
                role="listitem"
                className="absolute left-0 right-0 border-b border-line/60"
                style={{ height: ROW, transform: `translateY(${v.start - virtualizer.options.scrollMargin}px)` }}
              >
                <Link
                  to={`/problem/${p.slug}`}
                  className={`flex h-full items-center gap-3 px-3 transition-colors hover:bg-surface2 sm:gap-4 sm:px-5 ${p.hasContent ? '' : 'text-muted'}`}
                >
                  <span className="w-6 shrink-0" aria-label={solved ? 'Solved' : undefined}>
                    {solved ? <CheckIcon className="text-solved" size={18} /> : pr?.bookmarked ? <BookmarkIcon filled className="text-brand" size={16} /> : null}
                  </span>
                  <span className="w-12 shrink-0 font-mono text-xs text-muted">{p.id}</span>
                  <span className="min-w-0 flex-1">
                    <span className={`block truncate font-medium ${p.hasContent ? 'text-ink' : ''}`}>{p.title}</span>
                    <span className="block truncate text-xs text-muted">
                      {p.hasContent ? p.pattern : p.paidOnly ? 'Premium on the source site' : 'Coming soon'}
                      {p.topics[0] && <span className="hidden sm:inline"> · {topicName(p.topics[0])}</span>}
                    </span>
                  </span>
                  <span className="hidden sm:block">{p.hasContent && <LevelBadges progress={pr} />}</span>
                  <span className="w-16 shrink-0 text-right">
                    <DifficultyDot difficulty={p.difficulty} showLabel />
                  </span>
                </Link>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}
