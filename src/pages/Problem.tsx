import { useEffect, useMemo, useState } from 'react';
import { Link, useParams, useSearchParams } from 'react-router-dom';
import { AnimationPanel } from '../components/AnimationPanel';
import { AnswerPanel } from '../components/AnswerPanel';
import { DifficultyDot } from '../components/Difficulty';
import { BookmarkIcon, CheckIcon, ExternalIcon, LockIcon } from '../components/Icons';
import { HintLadder } from '../components/HintLadder';
import { QuestionMarkdown } from '../components/Markdown';
import { TopicDrawerButton, TopicRail } from '../components/TopicSidebar';
import { PageTransition } from '../components/PageTransition';
import { useDocumentMeta } from '../hooks/useDocumentMeta';
import { useIndex } from '../hooks/useIndex';
import { useProgress } from '../hooks/useProgress';
import { loadProblem } from '../lib/data';
import { isSolved, progressStore } from '../lib/progress';
import { reportProblemUrl } from '../lib/site';
import { pickTopic, rememberTopic } from '../lib/topicContext';
import type { ProblemContent, Topic } from '../lib/types';
import NotFound from './NotFound';

function firstSentence(md: string) {
  const text = md
    .split('\n')
    .find((l) => l.trim() && !l.startsWith('#'))
    ?.replace(/[`*_]/g, '')
    .trim();
  return text && text.length > 155 ? `${text.slice(0, 152)}…` : text;
}

type SideTab = 'question' | 'answer';

export default function Problem() {
  const { slug = '' } = useParams();
  const { problems, topics, loading: indexLoading } = useIndex();
  const progress = useProgress();
  const [content, setContent] = useState<ProblemContent | null>(null);
  const [failed, setFailed] = useState(false);
  const [wide, setWide] = useState(false);
  const [sideTab, setSideTab] = useState<SideTab>('question');
  const [revealed, setRevealed] = useState(false);
  // Below xl the panels stack; this switch shows one at a time.
  const [mobileView, setMobileView] = useState<'question' | 'animation'>('question');
  const summary = problems.find((p) => p.slug === slug);
  const [search] = useSearchParams();
  const topicParam = search.get('topic');

  // The roadmap station the learner is working through (see topicContext.ts).
  const problemTopics = useMemo(
    () => (content?.meta.topics ?? summary?.topics ?? []).map((t) => topics.find((x) => x.slug === t)).filter((t): t is Topic => t !== undefined),
    [content, summary, topics],
  );
  const station = useMemo(() => pickTopic(problemTopics, topicParam), [problemTopics, topicParam]);
  const stationNumber = station ? topics.findIndex((t) => t.slug === station.slug) + 1 : undefined;
  useEffect(() => {
    if (station) rememberTopic(station.slug);
  }, [station]);

  useEffect(() => {
    let alive = true;
    setContent(null);
    setSideTab('question');
    setRevealed(false);
    setMobileView('question');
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
      <div className="shell-full grid gap-4 py-4 xl:grid-cols-[64px_minmax(300px,27%)_1fr]" aria-busy="true">
        {[0, 1].map((i) => (
          <div key={i} className="card h-96 animate-pulse" />
        ))}
      </div>
    );
  }

  const pr = progress[meta.slug];
  const solved = isSolved(pr);
  const topicLinks = meta.topics.map((t) => topics.find((x) => x.slug === t)).filter((t) => t !== undefined);

  const sideTabCls = (active: boolean) =>
    `inline-flex min-h-[40px] flex-1 items-center justify-center gap-1.5 rounded-lg px-3 text-sm font-medium transition-colors ${
      active ? 'bg-surface text-ink shadow-soft' : 'text-muted hover:text-ink'
    }`;

  return (
    <PageTransition className="shell-full flex flex-col pb-8 pt-3 xl:h-[calc(100vh-4rem)] xl:pb-4 xl:pt-4">
      {/* Small screens: the station's problem list, and a switch between the question and the animation. */}
      <div className="sticky top-16 z-20 -mx-3 mb-3 flex shrink-0 items-center gap-2 bg-bg/85 px-3 py-2 backdrop-blur sm:-mx-4 sm:px-4 xl:hidden">
        {station && <TopicDrawerButton topic={station} station={stationNumber} problems={problems} progress={progress} currentSlug={meta.slug} />}
        <div role="tablist" aria-label="Show" className="ml-auto flex gap-1 rounded-lg bg-surface2 p-0.5">
          {(['question', 'animation'] as const).map((v) => (
            <button
              key={v}
              type="button"
              role="tab"
              aria-selected={mobileView === v}
              onClick={() => {
                setMobileView(v);
                window.scrollTo({ top: 0 });
              }}
              className={`h-8 rounded-md px-3 text-xs font-medium transition-colors ${mobileView === v ? 'bg-surface text-ink shadow-soft' : 'text-muted hover:text-ink'}`}
            >
              {v === 'question' ? 'Question' : 'Animation'}
            </button>
          ))}
        </div>
      </div>
      <div
        className={`grid gap-4 xl:min-h-0 xl:flex-1 ${
          wide ? 'xl:grid-cols-[64px_minmax(0,1fr)]' : 'xl:grid-cols-[64px_minmax(300px,27%)_minmax(0,1fr)]'
        }`}
      >
        {station && <TopicRail topic={station} station={stationNumber} problems={problems} progress={progress} currentSlug={meta.slug} />}
        {!wide && (
          <aside className={`card min-w-0 flex-col xl:flex xl:min-h-0 xl:overflow-hidden ${mobileView === 'question' ? 'flex' : 'hidden'}`} aria-label="Question and answer">
            <div className="shrink-0 border-b border-line p-2">
              <div role="tablist" aria-label="Problem" className="flex gap-1 rounded-xl bg-surface2 p-1">
                <button type="button" role="tab" aria-selected={sideTab === 'question'} className={sideTabCls(sideTab === 'question')} onClick={() => setSideTab('question')}>
                  Question
                </button>
                <button type="button" role="tab" aria-selected={sideTab === 'answer'} className={sideTabCls(sideTab === 'answer')} onClick={() => setSideTab('answer')}>
                  {!revealed && <LockIcon size={14} />} Answer
                </button>
              </div>
            </div>

            <div className="min-h-0 flex-1 overflow-y-auto p-4 sm:p-5" role="tabpanel">
              {sideTab === 'question' ? (
                <>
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
                    <QuestionMarkdown>{content.question}</QuestionMarkdown>
                  </div>
                  <p className="mt-6 border-t border-line pt-3 text-xs text-muted">
                    Something wrong or unclear?{' '}
                    <a href={reportProblemUrl(meta.id, meta.title, meta.slug)} target="_blank" rel="noreferrer noopener" className="text-accent hover:underline">
                      Report it
                    </a>
                  </p>
                </>
              ) : revealed ? (
                <AnswerPanel answer={content.answer} />
              ) : (
                <HintLadder key={meta.slug} answer={content.answer} pattern={meta.pattern} onReveal={() => setRevealed(true)} />
              )}
            </div>

            <div className="flex shrink-0 items-center gap-2 border-t border-line p-3">
              <a className="btn-ghost" href={meta.leetcodeUrl} target="_blank" rel="noreferrer noopener" title="Practice on LeetCode">
                Practice <ExternalIcon size={16} />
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
                className="icon-btn ml-auto"
                aria-pressed={Boolean(pr?.bookmarked)}
                aria-label={pr?.bookmarked ? 'Remove bookmark' : 'Bookmark this problem'}
                title={pr?.bookmarked ? 'Bookmarked' : 'Bookmark'}
                onClick={() => progressStore.toggleBookmark(meta.slug)}
              >
                <BookmarkIcon filled={Boolean(pr?.bookmarked)} className={pr?.bookmarked ? 'text-brand' : ''} />
              </button>
            </div>
          </aside>
        )}
        <section className={`card min-w-0 flex-col p-3 sm:p-4 xl:flex xl:min-h-0 xl:overflow-hidden ${mobileView === 'animation' ? 'flex' : 'hidden'}`} aria-label="Animation">
          <AnimationPanel key={meta.slug} content={content} wide={wide} onToggleWide={() => setWide((w) => !w)} />
        </section>
      </div>
    </PageTransition>
  );
}
