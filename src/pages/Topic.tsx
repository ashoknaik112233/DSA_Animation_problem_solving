import { useEffect, useMemo, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { ArrowRightIcon } from '../components/Icons';
import { PageTransition } from '../components/PageTransition';
import { ProblemCard } from '../components/ProblemCard';
import { ProgressRing } from '../components/ProgressRing';
import { StationStrip } from '../components/StationStrip';
import { preloadPython } from '../engine/preload';
import { useDocumentMeta } from '../hooks/useDocumentMeta';
import { useIndex } from '../hooks/useIndex';
import { useProgress } from '../hooks/useProgress';
import { isSolved } from '../lib/progress';
import { rememberTopic } from '../lib/topicContext';
import type { Difficulty } from '../lib/types';
import NotFound from './NotFound';

type Show = 'all' | 'ready' | 'soon';

export default function Topic() {
  const { slug = '' } = useParams();
  // Picking a station on the roadmap makes it the one the problem pages follow.
  useEffect(() => {
    if (slug) rememberTopic(slug);
  }, [slug]);
  const { problems, topics, loading } = useIndex();
  // Warm up the Python runtime so the first problem opens instantly.
  useEffect(() => preloadPython(), []);
  const progress = useProgress();
  const [show, setShow] = useState<Show>('all');
  const [diff, setDiff] = useState<Difficulty | 'all'>('all');
  const topic = topics.find((t) => t.slug === slug);
  const idx = topic ? topics.indexOf(topic) : -1;
  useDocumentMeta(topic ? topic.name : 'Topic', topic ? `${topic.name}: ${topic.blurb} ${topic.count} problems with animated solutions.` : undefined);

  const members = useMemo(
    () =>
      problems
        .filter((p) => p.topics.includes(slug))
        .sort((a, b) => Number(b.hasContent) - Number(a.hasContent) || Number(b.core ?? false) - Number(a.core ?? false) || a.id - b.id),
    [problems, slug],
  );
  if (loading) return <div className="shell py-8 text-muted">Loading…</div>;
  if (!topic) return <NotFound />;

  const solved = members.filter((p) => isSolved(progress[p.slug])).length;
  const visible = members.filter(
    (p) => (show === 'all' || (show === 'ready' ? p.hasContent : !p.hasContent)) && (diff === 'all' || p.difficulty === diff),
  );
  const prev = topics[idx - 1];
  const next = topics[idx + 1];
  const chip = (active: boolean) =>
    `inline-flex min-h-[44px] items-center rounded-2xl border px-4 text-sm font-medium transition-colors ${active ? 'border-ink bg-ink text-bg' : 'border-line bg-surface hover:bg-surface2'}`;

  return (
    <PageTransition className="shell pb-20 pt-8">
      {/* Back to the roadmap, and a strip of every station to jump between them. */}
      <div className="mb-6 flex items-center gap-3">
        <Link to="/" className="btn-ghost h-11 shrink-0 px-3" title="Back to the roadmap">
          <ArrowRightIcon size={16} className="rotate-180" />
          <span className="hidden sm:inline">Roadmap</span>
        </Link>
        <StationStrip topics={topics} problems={problems} progress={progress} currentSlug={slug} />
      </div>
      <header className="card mb-8 flex flex-col gap-6 p-6 sm:flex-row sm:items-center">
        <ProgressRing value={solved} max={Math.max(1, members.length)} size={88} stroke={8} label={`${solved} of ${members.length} solved`}>
          <span className="font-mono text-sm">{String(idx + 1).padStart(2, '0')}</span>
        </ProgressRing>
        <div className="flex-1">
          <p className="text-xs font-semibold uppercase tracking-wider text-muted">Station {idx + 1} of {topics.length}</p>
          <h1 className="text-3xl font-bold tracking-tight">{topic.name}</h1>
          <p className="mt-1 text-muted">{topic.blurb}</p>
        </div>
        <dl className="grid grid-cols-3 gap-4 text-center">
          <div><dt className="text-xs text-muted">Problems</dt><dd className="text-xl font-bold">{members.length}</dd></div>
          <div><dt className="text-xs text-muted">Animated</dt><dd className="text-xl font-bold">{topic.contentCount}</dd></div>
          <div><dt className="text-xs text-muted">Solved</dt><dd className="text-xl font-bold text-solved">{solved}</dd></div>
        </dl>
      </header>

      <div className="mb-6 flex flex-wrap gap-2" role="group" aria-label="Filters">
        {(['all', 'ready', 'soon'] as Show[]).map((s) => (
          <button key={s} type="button" className={chip(show === s)} aria-pressed={show === s} onClick={() => setShow(s)}>
            {s === 'all' ? 'All' : s === 'ready' ? 'Animated' : 'Coming soon'}
          </button>
        ))}
        <span className="mx-1 hidden w-px bg-line sm:block" />
        {(['all', 'Easy', 'Medium', 'Hard'] as const).map((d) => (
          <button key={d} type="button" className={chip(diff === d)} aria-pressed={diff === d} onClick={() => setDiff(d)}>
            {d === 'all' ? 'Any difficulty' : d}
          </button>
        ))}
      </div>

      {visible.length === 0 ? (
        <p className="card p-8 text-center text-muted">Nothing matches these filters yet.</p>
      ) : (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3 2xl:grid-cols-4">
          {visible.map((p, i) => (
            <ProblemCard key={p.slug} problem={p} progress={progress[p.slug]} index={i} topic={slug} />
          ))}
        </div>
      )}

      <nav className="mt-12 flex flex-wrap justify-between gap-3" aria-label="Previous and next station">
        {prev ? <Link className="btn-ghost" to={`/topic/${prev.slug}`}>← {prev.name}</Link> : <span />}
        {next && <Link className="btn-ghost" to={`/topic/${next.slug}`}>{next.name} →</Link>}
      </nav>
    </PageTransition>
  );
}
