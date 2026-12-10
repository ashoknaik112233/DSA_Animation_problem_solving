import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import { isSolved, type ProgressMap } from '../lib/progress';
import type { ProblemSummary, Topic } from '../lib/types';
import { NextIcon, PrevIcon } from './Icons';

interface Props {
  topics: Topic[];
  problems: ProblemSummary[];
  progress: ProgressMap;
  currentSlug: string;
}

/** Distance from either edge (px) where hovering slides the strip. */
const EDGE = 96;
/** Top sliding speed (px per frame) right at the edge. */
const MAX_SPEED = 14;

/**
 * Every roadmap station in one horizontal strip. On hover it shows arrow
 * buttons; resting the pointer near an edge slides the strip that way, and
 * the mouse wheel scrolls it sideways.
 */
export function StationStrip({ topics, problems, progress, currentSlug }: Props) {
  const ref = useRef<HTMLElement>(null);
  const speed = useRef(0);
  const frame = useRef<number>();
  const [canLeft, setCanLeft] = useState(false);
  const [canRight, setCanRight] = useState(false);

  const solvedBy = useMemo(() => {
    const m = new Map<string, number>();
    for (const p of problems) {
      if (!isSolved(progress[p.slug])) continue;
      for (const t of p.topics) m.set(t, (m.get(t) ?? 0) + 1);
    }
    return m;
  }, [problems, progress]);

  const update = useCallback(() => {
    const el = ref.current;
    if (!el) return;
    setCanLeft(el.scrollLeft > 2);
    setCanRight(el.scrollLeft + el.clientWidth < el.scrollWidth - 2);
  }, []);

  // Track whether there is more to see on either side.
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    update();
    const ro = new ResizeObserver(update);
    ro.observe(el);
    el.addEventListener('scroll', update, { passive: true });
    return () => {
      ro.disconnect();
      el.removeEventListener('scroll', update);
    };
  }, [update, topics.length]);

  // Vertical mouse wheel scrolls the strip sideways.
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const onWheel = (e: WheelEvent) => {
      if (Math.abs(e.deltaY) <= Math.abs(e.deltaX) || el.scrollWidth <= el.clientWidth) return;
      const atStart = el.scrollLeft <= 0 && e.deltaY < 0;
      const atEnd = el.scrollLeft + el.clientWidth >= el.scrollWidth - 1 && e.deltaY > 0;
      if (atStart || atEnd) return; // let the page scroll once the strip hits an end
      e.preventDefault();
      el.scrollLeft += e.deltaY;
    };
    el.addEventListener('wheel', onWheel, { passive: false });
    return () => el.removeEventListener('wheel', onWheel);
  }, []);

  // Keep the current station in view.
  useEffect(() => {
    const el = ref.current;
    const cur = el?.querySelector<HTMLElement>('[aria-current="page"]');
    if (el && cur) el.scrollTo({ left: cur.offsetLeft - el.clientWidth / 2 + cur.clientWidth / 2, behavior: 'smooth' });
  }, [currentSlug, topics.length]);

  // Edge sliding: a frame loop that runs while the pointer rests near an edge.
  const stopSlide = useCallback(() => {
    speed.current = 0;
    if (frame.current) cancelAnimationFrame(frame.current);
    frame.current = undefined;
  }, []);
  const tick = useCallback(() => {
    const el = ref.current;
    if (!el || speed.current === 0) {
      frame.current = undefined;
      return;
    }
    el.scrollLeft += speed.current;
    frame.current = requestAnimationFrame(tick);
  }, []);
  useEffect(() => stopSlide, [stopSlide]);

  const onMouseMove = (e: React.MouseEvent) => {
    const el = ref.current;
    if (!el || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const box = el.getBoundingClientRect();
    const x = e.clientX - box.left;
    let s = 0;
    if (x < EDGE) s = -MAX_SPEED * (1 - x / EDGE);
    else if (x > box.width - EDGE) s = MAX_SPEED * (1 - (box.width - x) / EDGE);
    speed.current = Math.round(s * 10) / 10;
    if (speed.current !== 0 && !frame.current) frame.current = requestAnimationFrame(tick);
  };

  const page = (dir: 1 | -1) => {
    const el = ref.current;
    if (el) el.scrollBy({ left: dir * el.clientWidth * 0.7, behavior: 'smooth' });
  };

  const arrow = 'absolute top-1/2 z-10 flex h-8 w-8 -translate-y-1/2 items-center justify-center rounded-full border border-line bg-surface text-muted shadow-soft transition-all hover:border-brand/60 hover:text-ink';

  return (
    <div className="group/strip relative min-w-0 flex-1">
      {/* Fades hint that more stations are off-screen. */}
      <span
        className={`pointer-events-none absolute inset-y-px left-px z-[5] w-16 rounded-l-xl bg-gradient-to-r from-surface to-transparent transition-opacity ${canLeft ? 'opacity-100' : 'opacity-0'}`}
        aria-hidden="true"
      />
      <span
        className={`pointer-events-none absolute inset-y-px right-px z-[5] w-16 rounded-r-xl bg-gradient-to-l from-surface to-transparent transition-opacity ${canRight ? 'opacity-100' : 'opacity-0'}`}
        aria-hidden="true"
      />
      <button
        type="button"
        onClick={() => page(-1)}
        aria-label="Show earlier stations"
        tabIndex={canLeft ? 0 : -1}
        className={`${arrow} left-1.5 ${canLeft ? 'opacity-0 group-hover/strip:opacity-100 focus-visible:opacity-100' : 'pointer-events-none opacity-0'}`}
      >
        <PrevIcon size={15} />
      </button>
      <button
        type="button"
        onClick={() => page(1)}
        aria-label="Show later stations"
        tabIndex={canRight ? 0 : -1}
        className={`${arrow} right-1.5 ${canRight ? 'opacity-0 group-hover/strip:opacity-100 focus-visible:opacity-100' : 'pointer-events-none opacity-0'}`}
      >
        <NextIcon size={15} />
      </button>

      <nav
        ref={ref}
        aria-label="Stations"
        onMouseMove={onMouseMove}
        onMouseLeave={stopSlide}
        className="no-scrollbar relative flex gap-1 overflow-x-auto rounded-xl border border-line bg-surface/60 p-1 backdrop-blur"
      >
        {topics.map((t, i) => {
          const current = t.slug === currentSlug;
          const done = solvedBy.get(t.slug) ?? 0;
          const complete = t.count > 0 && done >= t.count;
          return (
            <Link
              key={t.slug}
              to={`/topic/${t.slug}`}
              aria-current={current ? 'page' : undefined}
              className={`flex shrink-0 items-center gap-2 rounded-lg px-3 py-1.5 text-sm transition-colors ${
                current ? 'bg-brand/15 text-ink ring-1 ring-brand/40' : 'text-muted hover:bg-surface2 hover:text-ink'
              }`}
            >
              <span
                className={`flex h-5 w-5 items-center justify-center rounded-full font-mono text-[10px] font-semibold ${
                  complete ? 'bg-solved text-white' : current ? 'bg-brand text-white' : 'border border-line'
                }`}
              >
                {i + 1}
              </span>
              <span className="whitespace-nowrap font-medium">{t.name}</span>
              <span className={`font-mono text-[11px] ${done ? 'text-solved' : 'text-muted/70'}`}>
                {done}/{t.count}
              </span>
            </Link>
          );
        })}
      </nav>
    </div>
  );
}
