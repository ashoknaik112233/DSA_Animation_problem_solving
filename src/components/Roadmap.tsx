import { motion } from 'framer-motion';
import { useLayoutEffect, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import { isSolved, type ProgressMap } from '../lib/progress';
import type { ProblemSummary, Topic } from '../lib/types';
import { ProgressRing } from './ProgressRing';

interface Props {
  topics: Topic[];
  problems: ProblemSummary[];
  progress: ProgressMap;
}

interface Pt {
  x: number;
  y: number;
}

function columnsFor(width: number) {
  if (width >= 980) return 4;
  if (width >= 560) return 2;
  return 1;
}

/** Build a path through the station centres. In the snake layout, row changes
 *  happen at the left or right edge, so those links bulge outwards. */
function buildPath(points: Pt[], cols: number, bulge: number) {
  if (points.length === 0) return '';
  let d = `M ${points[0].x} ${points[0].y}`;
  for (let i = 1; i < points.length; i++) {
    const a = points[i - 1];
    const b = points[i];
    const rowChange = cols > 1 && i % cols === 0;
    if (rowChange) {
      const row = Math.floor((i - 1) / cols);
      const dir = row % 2 === 0 ? 1 : -1; // even rows run left→right and turn on the right
      d += ` C ${a.x + dir * bulge} ${a.y}, ${b.x + dir * bulge} ${b.y}, ${b.x} ${b.y}`;
    } else {
      d += ` L ${b.x} ${b.y}`;
    }
  }
  return d;
}

export function Roadmap({ topics, problems, progress }: Props) {
  const wrapRef = useRef<HTMLDivElement>(null);
  const nodeRefs = useRef<(HTMLLIElement | null)[]>([]);
  const [cols, setCols] = useState(4);
  const [geom, setGeom] = useState<{ d: string; w: number; h: number }>({ d: '', w: 0, h: 0 });

  useLayoutEffect(() => {
    const wrap = wrapRef.current;
    if (!wrap) return;
    const measure = () => {
      const width = wrap.clientWidth;
      const c = columnsFor(width);
      setCols(c);
      requestAnimationFrame(() => {
        const box = wrap.getBoundingClientRect();
        const pts = nodeRefs.current
          .slice(0, topics.length)
          .map((el) => {
            if (!el) return { x: 0, y: 0 };
            const r = el.getBoundingClientRect();
            return { x: r.left - box.left + r.width / 2, y: r.top - box.top + r.height / 2 };
          });
        const cardW = nodeRefs.current[0]?.getBoundingClientRect().width ?? 200;
        setGeom({ d: buildPath(pts, c, cardW / 2 + 16), w: box.width, h: box.height });
      });
    };
    measure();
    const ro = new ResizeObserver(measure);
    ro.observe(wrap);
    return () => ro.disconnect();
  }, [topics.length]);

  return (
    <div ref={wrapRef} className="relative">
      <svg className="pointer-events-none absolute inset-0 overflow-visible" width={geom.w} height={geom.h} aria-hidden="true">
        <defs>
          <linearGradient id="roadGradient" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stopColor="rgb(var(--brute))" />
            <stop offset="50%" stopColor="rgb(var(--better))" />
            <stop offset="100%" stopColor="rgb(var(--optimal))" />
          </linearGradient>
        </defs>
        <path d={geom.d} fill="none" strokeWidth={10} strokeLinecap="round" className="stroke-line" />
        <motion.path
          key={geom.d}
          d={geom.d}
          fill="none"
          stroke="url(#roadGradient)"
          strokeWidth={3}
          strokeLinecap="round"
          strokeDasharray="2 10"
          initial={{ strokeDashoffset: 0, opacity: 0 }}
          animate={{ strokeDashoffset: -240, opacity: 1 }}
          transition={{ strokeDashoffset: { duration: 12, ease: 'linear', repeat: Infinity }, opacity: { duration: 0.8 } }}
        />
      </svg>
      <ol className="relative grid gap-x-7 gap-y-9" style={{ gridTemplateColumns: `repeat(${cols}, minmax(0, 1fr))` }}>
        {topics.map((t, i) => {
          const row = Math.floor(i / cols);
          const inRow = i % cols;
          const col = cols > 1 && row % 2 === 1 ? cols - 1 - inRow : inRow;
          const members = problems.filter((p) => p.topics.includes(t.slug));
          const solved = members.filter((p) => isSolved(progress[p.slug])).length;
          return (
            <li
              key={t.slug}
              ref={(el) => {
                nodeRefs.current[i] = el;
              }}
              style={{ gridRow: row + 1, gridColumn: col + 1 }}
            >
              <motion.div initial={{ opacity: 0, scale: 0.94 }} animate={{ opacity: 1, scale: 1 }} transition={{ delay: 0.04 * i }}>
                <Link
                  to={`/topic/${t.slug}`}
                  className="card group relative flex items-center gap-4 p-4 transition-all hover:-translate-y-0.5 hover:shadow-lift"
                >
                  <div>
                    <ProgressRing value={solved} max={t.count} label={`${t.name}: ${solved} of ${t.count} solved`}>
                      <span className="font-mono">{String(i + 1).padStart(2, '0')}</span>
                    </ProgressRing>
                  </div>
                  <div className="min-w-0">
                    <h3 className="truncate font-semibold group-hover:text-brand">{t.name}</h3>
                    <p className="text-xs text-muted">
                      {t.count} problems
                      {t.contentCount > 0 && <span className="text-solved"> · {t.contentCount} animated</span>}
                    </p>
                    <p className="mt-0.5 text-xs text-muted">
                      {solved}/{t.count} solved
                    </p>
                  </div>
                </Link>
              </motion.div>
            </li>
          );
        })}
      </ol>
    </div>
  );
}
