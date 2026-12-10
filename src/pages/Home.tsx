import { motion } from 'framer-motion';
import { useEffect } from 'react';
import { Link } from 'react-router-dom';
import { BackupButtons } from '../components/BackupButtons';
import { ArrowRightIcon, SearchIcon } from '../components/Icons';
import { PageTransition } from '../components/PageTransition';
import { ProgressRing } from '../components/ProgressRing';
import { Roadmap } from '../components/Roadmap';
import { useSearch } from '../components/searchContext';
import { preloadPython } from '../engine/preload';
import { useDocumentMeta } from '../hooks/useDocumentMeta';
import { useIndex } from '../hooks/useIndex';
import { useProgress } from '../hooks/useProgress';
import { isSolved, levelCount, progressStore } from '../lib/progress';

const levels = [
  { cls: 'bg-brute', text: 'text-brute', label: 'Brute', note: 'The first idea that works. Usually slow, always honest.' },
  { cls: 'bg-better', text: 'text-better', label: 'Better', note: 'One insight removes the biggest waste.' },
  { cls: 'bg-optimal', text: 'text-optimal', label: 'Optimal', note: 'The interview answer, and why it is the best you can do.' },
];

const steps = [
  { n: '01', title: 'Pick a station', text: 'Follow the roadmap in order, or jump to the pattern you are stuck on.' },
  { n: '02', title: 'Watch it think', text: 'Brute, Better and Optimal run line by line, with every variable drawn as it changes.' },
  { n: '03', title: 'Write your own', text: 'Type your solution, press Run, and watch your code animate against the examples.' },
];

export default function Home() {
  useDocumentMeta(null);
  // Warm up the Python runtime so the first problem opens instantly.
  useEffect(() => preloadPython(), []);
  const { problems, topics, loading, error } = useIndex();
  const progress = useProgress();
  const { open } = useSearch();
  const available = problems.filter((p) => p.hasContent);
  const solved = available.filter((p) => isSolved(progress[p.slug])).length;
  const levelsWatched = available.reduce((n, p) => n + levelCount(progress[p.slug]), 0);
  const lastSlug = progressStore.getLast();
  const last = lastSlug ? problems.find((p) => p.slug === lastSlug && p.hasContent) : undefined;
  const firstUnsolved = available.find((p) => !isSolved(progress[p.slug]));
  const upNext = last ?? firstUnsolved;
  const pct = available.length ? Math.round((solved / available.length) * 100) : 0;

  const stats = [
    { value: problems.length || '–', label: 'classic problems' },
    { value: topics.length || '–', label: 'roadmap stations' },
    { value: 3, label: 'solutions each' },
    { value: '0', label: 'installs, runs in your browser' },
  ];

  return (
    <PageTransition className="pb-24">
      {/* Hero */}
      <section className="shell grid items-center gap-10 pb-12 pt-10 sm:pt-14 lg:grid-cols-12 lg:gap-12 lg:pt-20 2xl:pt-24">
        <div className="lg:col-span-7">
          <motion.p
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="mb-5 inline-flex items-center gap-2 rounded-full border border-line bg-surface/70 px-3 py-1 font-mono text-xs text-muted backdrop-blur"
          >
            <span className="flex gap-1">
              <span className="h-2 w-2 rounded-full bg-brute" />
              <span className="h-2 w-2 rounded-full bg-better" />
              <span className="h-2 w-2 rounded-full bg-optimal" />
            </span>
            Brute → Better → Optimal, animated
          </motion.p>
          <h1 className="text-[2.6rem] font-extrabold leading-[1.02] tracking-tight sm:text-6xl xl:text-7xl 2xl:text-[5.25rem]">
            Watch algorithms <span className="text-gradient">think</span>,
            <br className="hidden sm:block" /> line by line.
          </h1>
          <p className="mt-6 max-w-2xl text-lg leading-relaxed text-muted 2xl:text-xl">
            Classic interview problems, rewritten in plain words. Every one is solved three ways, and every solution runs in your browser with its
            variables drawn as it goes.
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <Link to={upNext ? `/problem/${upNext.slug}` : '/problems'} className="btn-solid h-12 px-5 text-base">
              {last ? 'Continue learning' : 'Start the journey'} <ArrowRightIcon size={18} />
            </Link>
            <button type="button" onClick={open} className="btn-ghost h-12 px-5 text-base">
              <SearchIcon size={18} /> Find a problem
              <kbd className="ml-1 hidden rounded-md border border-line px-1.5 font-mono text-[11px] text-muted sm:inline">Ctrl K</kbd>
            </button>
          </div>

          <dl className="mt-10 grid max-w-3xl grid-cols-2 gap-x-6 gap-y-5 border-t border-line pt-6 sm:grid-cols-4">
            {stats.map((s) => (
              <div key={s.label}>
                <dt className="sr-only">{s.label}</dt>
                <dd className="font-mono text-2xl font-semibold text-ink 2xl:text-3xl">{s.value}</dd>
                <dd className="mt-0.5 text-xs text-muted">{s.label}</dd>
              </div>
            ))}
          </dl>
        </div>

        {/* Progress card */}
        <div className="lg:col-span-5">
          <div className="card overflow-hidden">
            <div className="flex items-center gap-2 border-b border-line bg-surface2/60 px-4 py-2.5">
              <span className="h-2.5 w-2.5 rounded-full bg-brute/80" />
              <span className="h-2.5 w-2.5 rounded-full bg-better/80" />
              <span className="h-2.5 w-2.5 rounded-full bg-solved/80" />
              <span className="ml-2 font-mono text-xs text-muted">progress.py</span>
            </div>
            <div className="p-6 2xl:p-8">
              <div className="flex items-center gap-5">
                <ProgressRing value={solved} max={Math.max(1, available.length)} size={104} stroke={8} className="text-brand" label={`${solved} of ${available.length} problems solved`}>
                  <span className="text-xl font-bold">{pct}%</span>
                </ProgressRing>
                <div className="min-w-0">
                  <p className="text-sm text-muted">Your progress</p>
                  <p className="text-3xl font-bold">
                    {solved}
                    <span className="text-base font-medium text-muted"> / {available.length} solved</span>
                  </p>
                  <p className="text-sm text-muted">{levelsWatched} solution levels watched</p>
                </div>
              </div>

              {upNext && (
                <Link
                  to={`/problem/${upNext.slug}`}
                  className="group mt-6 flex items-center gap-3 rounded-xl border border-line bg-surface2/50 p-3 transition-colors hover:border-brand/50"
                >
                  <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-brand/15 font-mono text-xs text-brand">#{upNext.id}</span>
                  <span className="min-w-0 flex-1">
                    <span className="block text-[11px] font-semibold uppercase tracking-wider text-muted">{last ? 'Continue where you left off' : 'Up next'}</span>
                    <span className="block truncate font-medium">{upNext.title}</span>
                  </span>
                  <ArrowRightIcon size={18} className="shrink-0 text-muted transition-transform group-hover:translate-x-0.5 group-hover:text-ink" />
                </Link>
              )}

              <ul className="mt-6 space-y-3">
                {levels.map((s) => (
                  <li key={s.label} className="flex gap-3 text-sm">
                    <span className={`mt-1.5 h-2.5 w-2.5 shrink-0 rounded-full ${s.cls}`} />
                    <span>
                      <strong className={`font-semibold ${s.text}`}>{s.label}.</strong> <span className="text-muted">{s.note}</span>
                    </span>
                  </li>
                ))}
              </ul>
              <div className="mt-5 flex flex-wrap items-center justify-between gap-3 border-t border-line pt-4">
                <p className="text-xs text-muted">Saved in this browser. No account needed.</p>
                <BackupButtons />
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* How it works */}
      <section className="shell" aria-label="How it works">
        <ol className="grid gap-4 md:grid-cols-3">
          {steps.map((s) => (
            <li key={s.n} className="card flex gap-4 p-5 2xl:p-6">
              <span className="font-mono text-sm text-accent">{s.n}</span>
              <span>
                <span className="block font-semibold">{s.title}</span>
                <span className="mt-1 block text-sm leading-relaxed text-muted">{s.text}</span>
              </span>
            </li>
          ))}
        </ol>
      </section>

      {/* Roadmap */}
      <section aria-labelledby="roadmap-title" className="shell mt-16 2xl:mt-20">
        <div className="mb-8 flex flex-wrap items-end justify-between gap-3">
          <div>
            <p className="mb-1 font-mono text-xs uppercase tracking-widest text-accent">// learning path</p>
            <h2 id="roadmap-title" className="text-3xl font-bold tracking-tight 2xl:text-4xl">
              The roadmap
            </h2>
            <p className="mt-1 text-muted">Sixteen stations, in the order most people learn them. Pick one to see its problems.</p>
          </div>
          <Link to="/problems" className="btn-ghost">
            Browse every problem <ArrowRightIcon size={16} />
          </Link>
        </div>
        {error && <p className="card p-6 text-hard">Could not load the problem index: {error}</p>}
        {loading && !error ? (
          <div className="grid gap-7 sm:grid-cols-2 lg:grid-cols-4 2xl:grid-cols-6">
            {Array.from({ length: 12 }, (_, i) => (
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
