import { motion } from 'framer-motion';
import { Link } from 'react-router-dom';
import { ArrowRightIcon, SearchIcon } from '../components/Icons';
import { PageTransition } from '../components/PageTransition';
import { ProgressRing } from '../components/ProgressRing';
import { Roadmap } from '../components/Roadmap';
import { useSearch } from '../components/searchContext';
import { useDocumentMeta } from '../hooks/useDocumentMeta';
import { useIndex } from '../hooks/useIndex';
import { useProgress } from '../hooks/useProgress';
import { isSolved, levelCount, progressStore } from '../lib/progress';

const steps = [
  { cls: 'bg-brute', label: 'Brute', text: 'The first idea that works. Usually slow, always honest.' },
  { cls: 'bg-better', label: 'Better', text: 'One insight removes the biggest waste.' },
  { cls: 'bg-optimal', label: 'Optimal', text: 'The interview answer – and why it is the best you can do.' },
];

export default function Home() {
  useDocumentMeta(null);
  const { problems, topics, loading, error } = useIndex();
  const progress = useProgress();
  const { open } = useSearch();
  const available = problems.filter((p) => p.hasContent);
  const solved = available.filter((p) => isSolved(progress[p.slug])).length;
  const levelsWatched = available.reduce((n, p) => n + levelCount(progress[p.slug]), 0);
  const lastSlug = progressStore.getLast();
  const last = lastSlug ? problems.find((p) => p.slug === lastSlug && p.hasContent) : undefined;
  const firstUnsolved = available.find((p) => !isSolved(progress[p.slug]));

  return (
    <PageTransition className="mx-auto max-w-6xl px-4 pb-20 sm:px-5">
      <section className="grid items-center gap-8 py-12 sm:py-16 lg:grid-cols-[1.4fr_1fr]">
        <div>
          <motion.p initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="mb-4 inline-flex items-center gap-2 rounded-full border border-line bg-surface px-3 py-1 text-xs font-medium text-muted">
            <span className="flex gap-1">
              <span className="h-2 w-2 rounded-full bg-brute" />
              <span className="h-2 w-2 rounded-full bg-better" />
              <span className="h-2 w-2 rounded-full bg-optimal" />
            </span>
            Brute → Better → Optimal, animated
          </motion.p>
          <h1 className="text-4xl font-bold leading-[1.05] tracking-tight sm:text-6xl">
            Watch algorithms <span className="bg-gradient-to-r from-brute via-better to-optimal bg-clip-text text-transparent">think</span>, line by line.
          </h1>
          <p className="mt-5 max-w-xl text-lg text-muted">
            Classic interview problems, rewritten in plain words. Every one is solved three ways, and every solution runs in your
            browser with its variables drawn as it goes.
          </p>
          <div className="mt-7 flex flex-wrap gap-3">
            <Link to={last ? `/problem/${last.slug}` : firstUnsolved ? `/problem/${firstUnsolved.slug}` : '/problems'} className="btn-solid">
              {last ? `Continue: ${last.title}` : 'Start the journey'} <ArrowRightIcon size={18} />
            </Link>
            <button type="button" onClick={open} className="btn-ghost">
              <SearchIcon size={18} /> Find a problem
            </button>
          </div>
        </div>
        <div className="card p-6">
          <div className="flex items-center gap-5">
            <ProgressRing value={solved} max={Math.max(1, available.length)} size={96} stroke={9} label={`${solved} of ${available.length} problems solved`}>
              <span className="text-lg font-bold">{available.length ? Math.round((solved / available.length) * 100) : 0}%</span>
            </ProgressRing>
            <div>
              <p className="text-sm text-muted">Your progress</p>
              <p className="text-2xl font-bold">
                {solved}
                <span className="text-base font-medium text-muted"> / {available.length} solved</span>
              </p>
              <p className="text-sm text-muted">{levelsWatched} solution levels watched</p>
            </div>
          </div>
          <ul className="mt-6 space-y-3">
            {steps.map((s) => (
              <li key={s.label} className="flex gap-3 text-sm">
                <span className={`mt-1.5 h-2.5 w-2.5 shrink-0 rounded-full ${s.cls}`} />
                <span>
                  <strong className="font-semibold">{s.label}.</strong> <span className="text-muted">{s.text}</span>
                </span>
              </li>
            ))}
          </ul>
          <p className="mt-5 text-xs text-muted">
            {problems.length.toLocaleString()} problems listed · {available.length} fully explained so far · progress is saved in this browser
          </p>
        </div>
      </section>

      <section aria-labelledby="roadmap-title">
        <div className="mb-6 flex flex-wrap items-end justify-between gap-3">
          <div>
            <h2 id="roadmap-title" className="text-2xl font-bold tracking-tight">The roadmap</h2>
            <p className="text-muted">Sixteen stations, in the order most people learn them.</p>
          </div>
          <Link to="/problems" className="text-sm font-medium text-brand hover:underline">
            Browse every problem →
          </Link>
        </div>
        {error && <p className="card p-6 text-hard">Could not load the problem index: {error}</p>}
        {loading && !error ? (
          <div className="grid gap-7 sm:grid-cols-2 lg:grid-cols-4">
            {Array.from({ length: 8 }, (_, i) => (
              <div key={i} className="card h-24 animate-pulse" />
            ))}
          </div>
        ) : (
          <Roadmap topics={topics} problems={problems} progress={progress} />
        )}
      </section>
    </PageTransition>
  );
}
