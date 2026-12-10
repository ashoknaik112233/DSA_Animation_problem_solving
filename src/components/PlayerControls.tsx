import { useEffect } from 'react';
import { SPEEDS } from '../hooks/usePlayer';
import { NextIcon, PauseIcon, PlayIcon, PrevIcon, ResetIcon } from './Icons';

interface Props {
  index: number;
  total: number;
  playing: boolean;
  speed: number;
  onToggle: () => void;
  onNext: () => void;
  onPrev: () => void;
  onReset: () => void;
  onSeek: (i: number) => void;
  onSpeed: (s: number) => void;
  accent: string;
}

function typing(target: EventTarget | null) {
  const el = target as HTMLElement | null;
  if (!el) return false;
  return el.tagName === 'INPUT' || el.tagName === 'TEXTAREA' || el.tagName === 'SELECT' || el.isContentEditable;
}

export function PlayerControls({ index, total, playing, speed, onToggle, onNext, onPrev, onReset, onSeek, onSpeed, accent }: Props) {
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (typing(e.target) || e.ctrlKey || e.metaKey || e.altKey) return;
      if (document.querySelector('[role="dialog"]')) return;
      if (e.key === 'ArrowRight') {
        e.preventDefault();
        onNext();
      } else if (e.key === 'ArrowLeft') {
        e.preventDefault();
        onPrev();
      } else if (e.key === ' ') {
        const tag = (e.target as HTMLElement | null)?.tagName;
        if (tag === 'BUTTON' || tag === 'A') return; // let Space activate focused controls
        e.preventDefault();
        onToggle();
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [onNext, onPrev, onToggle]);

  const pct = total > 1 ? (index / (total - 1)) * 100 : 0;
  const soft = accent.replace(/\)\)$/, ') / 0.55)');
  const ghost =
    'inline-flex h-7 w-7 items-center justify-center rounded-full text-muted transition-colors hover:bg-surface2 hover:text-ink disabled:opacity-30 disabled:hover:bg-transparent';

  return (
    <div className="flex shrink-0 flex-wrap items-center gap-x-3 gap-y-2 rounded-xl border border-line bg-surface2/40 py-1 pl-1 pr-2.5">
      <div className="flex items-center gap-0.5 rounded-full border border-line bg-surface p-0.5">
        <button type="button" className={ghost} onClick={onReset} aria-label="Reset to first step" title="Reset">
          <ResetIcon size={14} />
        </button>
        <button type="button" className={ghost} onClick={onPrev} aria-label="Previous step (Left arrow)" title="Previous (←)" disabled={index === 0}>
          <PrevIcon size={15} />
        </button>
        <button
          type="button"
          className="mx-0.5 inline-flex h-8 w-8 items-center justify-center rounded-full text-bg transition hover:scale-105 hover:brightness-110 active:scale-95 disabled:opacity-40"
          style={{ background: accent, boxShadow: `0 4px 12px -4px ${soft}, inset 0 1px 0 rgb(255 255 255 / 0.25)` }}
          onClick={onToggle}
          aria-label={playing ? 'Pause (Space)' : 'Play (Space)'}
          title={playing ? 'Pause (Space)' : 'Play (Space)'}
          disabled={total === 0}
        >
          {playing ? <PauseIcon size={14} /> : <PlayIcon size={14} className="translate-x-px" />}
        </button>
        <button type="button" className={ghost} onClick={onNext} aria-label="Next step (Right arrow)" title="Next (→)" disabled={index >= total - 1}>
          <NextIcon size={15} />
        </button>
      </div>

      <div className="flex min-w-[180px] flex-1 items-center gap-3">
        <input
          type="range"
          min={0}
          max={Math.max(0, total - 1)}
          value={index}
          onChange={(e) => onSeek(Number(e.target.value))}
          className="step-range h-5 w-full"
          style={{ '--range-accent': accent, '--range-fill': `${pct}%` } as React.CSSProperties}
          aria-label="Step"
          disabled={total === 0}
        />
        <span className="flex shrink-0 items-baseline gap-1 text-xs text-muted">
          <span className="hidden font-sans sm:inline">Step</span>
          <span className="font-mono" aria-live="off">
            <span className="font-semibold text-ink">{total ? index + 1 : 0}</span> / {total}
          </span>
        </span>
      </div>

      <label className="relative flex items-center">
        <span className="sr-only">Playback speed</span>
        <select
          className="h-7 cursor-pointer appearance-none rounded-full border border-line bg-surface pl-3 pr-7 font-mono text-xs text-ink transition-colors hover:bg-surface2"
          value={speed}
          onChange={(e) => onSpeed(Number(e.target.value))}
          aria-label="Playback speed"
          title="Playback speed"
        >
          {SPEEDS.map((s) => (
            <option key={s} value={s}>
              {s}× speed
            </option>
          ))}
        </select>
        <svg className="pointer-events-none absolute right-2.5 text-muted" width="10" height="10" viewBox="0 0 10 10" aria-hidden="true">
          <path d="M2 3.5 5 6.5 8 3.5" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
        </svg>
      </label>
    </div>
  );
}
