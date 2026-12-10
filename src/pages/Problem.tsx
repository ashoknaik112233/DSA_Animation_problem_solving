import { useEffect, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { AnimationPanel } from '../components/AnimationPanel';
import { AnswerPanel } from '../components/AnswerPanel';
import { DifficultyDot } from '../components/Difficulty';
import { BookmarkIcon, CheckIcon, ExpandIcon, ExternalIcon } from '../components/Icons';
import { Markdown } from '../components/Markdown';
import { PageTransition } from '../components/PageTransition';
import { useDocumentMeta } from '../hooks/useDocumentMeta';
import { useIndex } from '../hooks/useIndex';
import { useProgress } from '../hooks/useProgress';
import { loadProblem } from '../lib/data';
import { isSolved, progressStore } from '../lib/progress';
import type { ProblemContent } from '../lib/types';
import NotFound from './NotFound';

function firstSentence(md: string) {
  const text = md
    .split('\n')
    .find((l) => l.trim() && !l.startsWith('#'))
    ?.replace(/[`*_]/g, '')
    .trim();
  return text && text.length > 155 ? `${text.slice(0, 152)}…` : text;
}

function PanelCard({ title, children, className = '', action }: { title: string; children: React.ReactNode; className?: string; action?: React.ReactNode }) {
  return (
    <section className={`card flex min-w-0 flex-col p-4 sm:p-5 xl:sticky xl:top-20 xl:max-h-[calc(100vh-6rem)] xl:overflow-y-auto ${className}`} aria-label={title}>
      <div className="mb-3 flex items-center justify-between gap-2">
        <h2 className="text-xs font-semibold uppercase tracking-wider text-muted">{title}</h2>
        {action}
      </div>
      {children}
    </section>
  );
}

export default function Problem() {
  const { slug = '' } = useParams();
  const { problems, topics, loading: indexLoading } = useIndex();
  const progress = useProgress();
  const [content, setContent] = useState<ProblemContent | null>(null);
  const [failed, setFailed] = useState(false);
  const [wide, setWide] = useState(false);
  const summary = problems.find((p) => p.slug === slug);

  useEffect(() => {
    let alive = true;
    setContent(null);
    setFailed(false);
    loadProblem(slug)
      .then((c) => {
        if (!alive) return;
        setContent(c);
        progressStore.setLast(slug);
      })
      .catch(() => alive && setFailed(true));
    return () => {
      alive = false;
    };
  }, [slug]);

  const meta = content?.meta;
  useDocumentMeta(
    meta ? `${meta.id}. ${meta.title} – Brute, Better, Optimal` : summary ? `${summary.id}. ${summary.title}` : 'Problem',
    content ? `${firstSentence(content.question) ?? ''} Explained in plain words with three animated solutions.` : undefined,
  );

  if (failed) {
    if (indexLoading) return null;
    if (!summary) return <NotFound />;
    return (
      <PageTransition className="mx-auto max-w-2xl px-5 py-16 text-center">
        <p className="font-mono text-sm text-muted">#{summary.id}</p>
        <h1 className="mt-1 text-3xl font-bold">{summary.title}</h1>
        <div className="mt-2 flex justify-center">
          <DifficultyDot difficulty={summary.difficulty} showLabel />
        </div>
        <p className="mt-6 text-muted">
          {summary.paidOnly
            ? 'This problem is premium-only on the source site, so we do not cover it yet.'
            : 'The explanation and animations for this problem are coming soon.'}
        </p>
        <div className="mt-6 flex flex-wrap justify-center gap-3">
          <a className="btn-solid" href={`https://leetcode.com/problems/${summary.slug}/`} target="_blank" rel="noreferrer noopener">
            Practice on LeetCode <ExternalIcon size={16} />
          </a>
          {summary.topics[0] && (
            <Link className="btn-ghost" to={`/topic/${summary.topics[0]}`}>
              More {topics.find((t) => t.slug === summary.topics[0])?.name ?? 'problems'}
            </Link>
          )}
        </div>
      </PageTransition>
    );
  }

  if (!content || !meta) {
    return (
      <div className="mx-auto grid max-w-[1800px] gap-4 px-3 py-6 sm:px-5 xl:grid-cols-[1fr_1fr_1.5fr]" aria-busy="true">
        {[0, 1, 2].map((i) => (
          <div key={i} className="card h-96 animate-pulse" />
        ))}
      </div>
    );
  }

  const pr = progress[meta.slug];
  const solved = isSolved(pr);
  const topicLinks = meta.topics.map((t) => topics.find((x) => x.slug === t)).filter((t) => t !== undefined);

  return (
    <PageTransition className="mx-auto max-w-[1800px] px-3 pb-16 pt-4 sm:px-5">
      <nav className="mb-3 text-sm text-muted" aria-label="Breadcrumb">
        <Link to="/" className="hover:text-ink">Roadmap</Link>
        {topicLinks[0] && (
          <>
            {' / '}
            <Link to={`/topic/${topicLinks[0].slug}`} className="hover:text-ink">{topicLinks[0].name}</Link>
          </>
        )}
        {' / '}
        <span className="text-ink">{meta.title}</span>
      </nav>
      <div className={`grid gap-4 ${wide ? '' : 'xl:grid-cols-[minmax(0,0.85fr)_minmax(0,0.85fr)_minmax(0,1.6fr)]'}`}>
        {!wide && (
          <PanelCard title="Question">
            <h1 className="text-2xl font-bold leading-tight tracking-tight">
              <span className="font-mono text-lg text-muted">{meta.id}.</span> {meta.title}
            </h1>
            <div className="mt-2 flex flex-wrap items-center gap-2">
              <DifficultyDot difficulty={meta.difficulty} showLabel />
              <span className="chip text-muted">{meta.pattern}</span>
              {topicLinks.map((t) => (
                <Link key={t.slug} to={`/topic/${t.slug}`} className="chip text-muted hover:text-ink">
                  {t.name}
                </Link>
              ))}
            </div>
            <div className="mt-2">
              <Markdown>{content.question}</Markdown>
            </div>
            <div className="mt-auto flex flex-wrap gap-2 pt-4">
              <a className="btn-ghost" href={meta.leetcodeUrl} target="_blank" rel="noreferrer noopener">
                Practice on LeetCode <ExternalIcon size={16} />
              </a>
              <button
                type="button"
                className={`btn ${solved ? 'bg-solved text-white' : 'border border-line bg-surface hover:bg-surface2'}`}
                aria-pressed={solved}
                onClick={() => progressStore.toggleSolved(meta.slug)}
              >
                <CheckIcon size={16} /> {solved ? 'Solved' : 'Mark solved'}
              </button>
              <button
                type="button"
                className="icon-btn"
                aria-pressed={Boolean(pr?.bookmarked)}
                aria-label={pr?.bookmarked ? 'Remove bookmark' : 'Bookmark this problem'}
                title={pr?.bookmarked ? 'Bookmarked' : 'Bookmark'}
                onClick={() => progressStore.toggleBookmark(meta.slug)}
              >
                <BookmarkIcon filled={Boolean(pr?.bookmarked)} className={pr?.bookmarked ? 'text-brand' : ''} />
              </button>
            </div>
          </PanelCard>
        )}
        {!wide && (
          <PanelCard title="Answer">
            <AnswerPanel answer={content.answer} />
          </PanelCard>
        )}
        <PanelCard
          title={wide ? `${meta.id}. ${meta.title} · Animation` : 'Animation'}
          action={
            <button
              type="button"
              className="hidden items-center gap-1.5 rounded-xl px-2 py-1 text-xs text-muted hover:bg-surface2 hover:text-ink xl:inline-flex"
              onClick={() => setWide((w) => !w)}
              aria-pressed={wide}
            >
              <ExpandIcon size={14} /> {wide ? 'Show question & answer' : 'Wide view'}
            </button>
          }
        >
          <AnimationPanel content={content} wide={wide} />
        </PanelCard>
      </div>
    </PageTransition>
  );
}
