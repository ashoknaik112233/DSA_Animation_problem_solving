import { useEffect, useMemo, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import { Link } from 'react-router-dom';
import { isSolved, type ProgressMap } from '../lib/progress';
import { problemHref } from '../lib/topicContext';
import type { ProblemSummary, Topic } from '../lib/types';
import { CheckIcon, CloseIcon, NextIcon } from './Icons';

interface Props {
  /** The roadmap station the learner is working through. */
  topic: Topic;
  /** Position of the station on the roadmap (1-based), for the "Station 01" label. */
  station?: number;
  problems: ProblemSummary[];
  progress: ProgressMap;
  currentSlug: string;
}

/** Width of the collapsed rail. Badges stay centred in this column when it widens. */
const RAIL = 64;
const PANEL = 340;
const OPEN_DELAY = 90;
const CLOSE_DELAY = 180;

const DIFF: Record<string, string> = {
  Easy: 'text-easy bg-easy/10 border-easy/25',
  Medium: 'text-medium bg-medium/10 border-medium/25',
  Hard: 'text-hard bg-hard/10 border-hard/25',
};

export function ListIcon({ size = 16 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2} strokeLinecap="round" aria-hidden="true">
      <path d="M9 6h11M9 12h11M9 18h11" />
      <circle cx="4.5" cy="6" r="1" fill="currentColor" />
      <circle cx="4.5" cy="12" r="1" fill="currentColor" />
      <circle cx="4.5" cy="18" r="1" fill="currentColor" />
    </svg>
  );
}

/** The station's problems in roadmap order (same order as the topic page). */
export function useStation(topic: Topic | undefined, problems: ProblemSummary[], progress: ProgressMap, currentSlug: string) {
  return useMemo(() => {
    const members = topic
      ? problems
          .filter((p) => p.topics.includes(topic.slug))
          .sort((a, b) => Number(b.hasContent) - Number(a.hasContent) || Number(b.core ?? false) - Number(a.core ?? false) || a.id - b.id)
      : [];
    const solved = members.filter((p) => isSolved(progress[p.slug])).length;
    const at = members.findIndex((p) => p.slug === currentSlug);
    return { members, solved, at, prev: at > 0 ? members[at - 1] : undefined, next: at >= 0 ? members[at + 1] : undefined };
  }, [topic, problems, progress, currentSlug]);
}

/** Small progress ring showing "solved / total". */
function Ring({ solved, total, size = 40 }: { solved: number; total: number; size?: number }) {
  const stroke = 3.5;
  const r = (size - stroke) / 2;
  const c = 2 * Math.PI * r;
  const pct = total ? solved / total : 0;
  return (
    <span className="relative inline-flex shrink-0 items-center justify-center" style={{ width: size, height: size }}>
      <svg width={size} height={size} className="-rotate-90" aria-hidden="true">
        <circle cx={size / 2} cy={size / 2} r={r} fill="none" strokeWidth={stroke} className="stroke-line" />
        <circle
          cx={size / 2}
          cy={size / 2}
          r={r}
          fill="none"
          strokeWidth={stroke}
          strokeLinecap="round"
          className="stroke-solved transition-all duration-500"
          strokeDasharray={c}
          strokeDashoffset={c * (1 - pct)}
        />
      </svg>
      <span className="absolute font-mono text-[10px] font-semibold leading-none">
        {solved}
        <span className="text-muted">/{total}</span>
      </span>
    </span>
  );
}

function Panel({ topic, station, problems, progress, currentSlug, expanded, onClose }: Props & { expanded: boolean; onClose?: () => void }) {
  const { members, solved, at, next } = useStation(topic, problems, progress, currentSlug);
  const listRef = useRef<HTMLOListElement>(null);
  const fade = `transition-opacity duration-150 ${expanded ? 'opacity-100 delay-75' : 'pointer-events-none opacity-0'}`;

  useEffect(() => {
    listRef.current?.querySelector<HTMLElement>('[aria-current="page"]')?.scrollIntoView({ block: 'nearest' });
  }, [currentSlug, expanded]);

  return (
    <div className="flex h-full min-h-0 flex-col" style={{ width: expanded && !onClose ? PANEL : undefined }}>
      {/* Header */}
      <div className="flex shrink-0 items-center gap-1 border-b border-line py-3">
        <span className="flex shrink-0 justify-center" style={{ width: RAIL }} title={`${topic.name}: ${solved} of ${members.length} solved`}>
          <Ring solved={solved} total={members.length} />
        </span>
        <div className={`min-w-0 flex-1 pr-3 ${fade}`}>
          <p className="font-mono text-[10px] uppercase tracking-widest text-accent">
            {station ? `Station ${String(station).padStart(2, '0')}` : 'Roadmap station'}
          </p>
          <Link to={`/topic/${topic.slug}`} className="block truncate text-base font-bold leading-snug hover:text-brand">
            {topic.name}
          </Link>
          <p className="text-[11px] text-muted">
            {solved} of {members.length} solved
            {at >= 0 && <> · you are on {at + 1}</>}
          </p>
        </div>
        {onClose && (
          <button type="button" className="icon-btn mr-3 h-9 w-9 shrink-0" onClick={onClose} aria-label="Close problem list">
            <CloseIcon size={16} />
          </button>
        )}
      </div>

      {/* Track */}
      <ol ref={listRef} className="no-scrollbar relative min-h-0 flex-1 overflow-y-auto overflow-x-hidden py-2">
        {members.map((p, i) => {
          const current = p.slug === currentSlug;
          const done = isSolved(progress[p.slug]);
          const nextDone = i + 1 < members.length && isSolved(progress[members[i + 1].slug]);
          return (
            <li key={p.slug} className="relative">
              {/* Track segment to the next stop; green between two solved stops. */}
              {i < members.length - 1 && (
                <span
                  className={`absolute top-1/2 h-full w-0.5 ${done && nextDone ? 'bg-solved/60' : 'bg-line'}`}
                  style={{ left: RAIL / 2 - 1 }}
                  aria-hidden="true"
                />
              )}
              <Link
                to={problemHref(p.slug, topic.slug)}
                aria-current={current ? 'page' : undefined}
                title={expanded ? undefined : `${i + 1}. ${p.title}`}
                className={`group relative mx-1.5 flex items-center rounded-xl py-2 transition-colors ${current ? 'bg-brand/10' : 'hover:bg-surface2'}`}
              >
                <span className="flex shrink-0 justify-center" style={{ width: RAIL - 12 }}>
                  <span
                    className={`relative z-10 flex h-7 w-7 items-center justify-center rounded-full font-mono text-[11px] font-semibold transition-all ${
                      current
                        ? 'bg-brand text-white ring-4 ring-brand/25'
                        : done
                          ? 'bg-solved text-white'
                          : 'border-2 border-line bg-surface text-muted group-hover:border-brand/60 group-hover:text-ink'
                    } ${p.hasContent ? '' : 'opacity-50'}`}
                  >
                    {done && !current ? <CheckIcon size={13} /> : i + 1}
                  </span>
                </span>
                <span className={`flex min-w-0 flex-1 items-center gap-2 pr-2 ${fade}`}>
                  <span className="min-w-0 flex-1">
                    <span className={`block truncate text-[13px] leading-tight ${current ? 'font-semibold text-ink' : done ? 'text-muted' : 'text-ink/90'}`}>
                      {p.title}
                    </span>
                    <span className="mt-0.5 block font-mono text-[10px] text-muted">
                      #{p.id}
                      {current ? ' · now' : done ? ' · solved' : !p.hasContent ? ' · soon' : ''}
                    </span>
                  </span>
                  <span className={`shrink-0 rounded-md border px-1.5 py-0.5 text-[10px] font-medium ${DIFF[p.difficulty] ?? 'border-line text-muted'}`}>
                    {p.difficulty}
                  </span>
                </span>
              </Link>
            </li>
          );
        })}
      </ol>

      {/* Footer: next problem, or back to the roadmap at the end of the station. */}
      <Link
        to={next ? problemHref(next.slug, topic.slug) : '/'}
        className="group flex shrink-0 items-center gap-1 border-t border-line py-3 transition-colors hover:bg-surface2"
        title={next ? `Next: ${next.title}` : 'Back to the roadmap'}
      >
        <span className="flex shrink-0 justify-center" style={{ width: RAIL }}>
          <span className="flex h-8 w-8 items-center justify-center rounded-full border border-line bg-surface text-muted transition-colors group-hover:border-brand/60 group-hover:text-ink">
            {next ? <NextIcon size={15} /> : <ListIcon size={14} />}
          </span>
        </span>
        <span className={`min-w-0 flex-1 pr-3 ${fade}`}>
          <span className="block text-[10px] font-semibold uppercase tracking-wider text-muted">{next ? 'Next problem' : 'Station complete'}</span>
          <span className="block truncate text-[13px] font-medium">{next ? next.title : 'Back to the roadmap'}</span>
        </span>
      </Link>
    </div>
  );
}

/**
 * Large screens: an always-visible rail beside the question. It shows the
 * station's problems as stops on a track and widens over the page on hover
 * (or keyboard focus) to show their titles.
 */
export function TopicRail(props: Props) {
  const [open, setOpen] = useState(false);
  const timer = useRef<ReturnType<typeof setTimeout>>();
  const schedule = (next: boolean) => {
    clearTimeout(timer.current);
    timer.current = setTimeout(() => setOpen(next), next ? OPEN_DELAY : CLOSE_DELAY);
  };
  useEffect(() => () => clearTimeout(timer.current), []);
  useEffect(() => setOpen(false), [props.currentSlug]);
  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => e.key === 'Escape' && setOpen(false);
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [open]);

  return (
    <>
      {createPortal(
        <div
          className={`pointer-events-none fixed inset-0 top-16 z-20 hidden bg-bg/55 backdrop-blur-[2px] transition-opacity duration-200 xl:block ${open ? 'opacity-100' : 'opacity-0'}`}
          aria-hidden="true"
        />,
        document.body,
      )}
      <nav
        aria-label={`${props.topic.name} problems`}
        className="relative hidden min-h-0 xl:block"
        style={{ width: RAIL }}
        onMouseEnter={() => schedule(true)}
        onMouseLeave={() => schedule(false)}
        onFocus={() => schedule(true)}
        onBlur={(e) => {
          if (!e.currentTarget.contains(e.relatedTarget as Node | null)) schedule(false);
        }}
      >
        <div
          className={`absolute inset-y-0 left-0 z-30 overflow-hidden rounded-2xl border bg-surface transition-[width,box-shadow,border-color] duration-200 ease-out ${
            open ? 'border-brand/40 shadow-lift' : 'border-line shadow-soft'
          }`}
          style={{ width: open ? PANEL : RAIL }}
        >
          <div className="h-full" style={{ width: PANEL }}>
            <Panel {...props} expanded={open} />
          </div>
        </div>
      </nav>
    </>
  );
}

/** Smaller screens: a button that opens the same list as a drawer. */
export function TopicDrawerButton(props: Props) {
  const [open, setOpen] = useState(false);
  const { members, solved } = useStation(props.topic, props.problems, props.progress, props.currentSlug);
  useEffect(() => setOpen(false), [props.currentSlug]);
  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => e.key === 'Escape' && setOpen(false);
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [open]);

  return (
    <>
      <button
        type="button"
        onClick={() => setOpen(true)}
        aria-expanded={open}
        className="inline-flex h-8 items-center gap-1.5 rounded-lg border border-line bg-surface px-2.5 text-xs font-medium text-muted transition-colors hover:text-ink xl:hidden"
      >
        <ListIcon size={14} /> {props.topic.name}
        <span className="font-mono">
          {solved}/{members.length}
        </span>
      </button>
      {open &&
        createPortal(
          <div className="fixed inset-0 z-50 xl:hidden" role="dialog" aria-modal="true" aria-label={`${props.topic.name} problems`}>
            <button type="button" className="absolute inset-0 bg-black/50 backdrop-blur-sm" onClick={() => setOpen(false)} aria-label="Close problem list" tabIndex={-1} />
            <div className="absolute inset-y-0 left-0 w-[320px] max-w-[88vw] border-r border-line bg-surface shadow-lift">
              <Panel {...props} expanded onClose={() => setOpen(false)} />
            </div>
          </div>,
          document.body,
        )}
    </>
  );
}
