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

  return (
    <div className="flex flex-col gap-3">
      <div className="flex items-center gap-3">
        <span className="w-24 shrink-0 font-mono text-xs text-muted" aria-live="off">
          {total ? index + 1 : 0} / {total}
        </span>
        <input
          type="range"
          min={0}
          max={Math.max(0, total - 1)}
          value={index}
          onChange={(e) => onSeek(Number(e.target.value))}
          className="h-11 w-full cursor-pointer"
          style={{ accentColor: accent }}
          aria-label="Step"
          disabled={total === 0}
        />
      </div>
      <div className="flex flex-wrap items-center gap-2">
        <button type="button" className="icon-btn" onClick={onReset} aria-label="Reset to first step" title="Reset">
          <ResetIcon />
        </button>
        <button type="button" className="icon-btn" onClick={onPrev} aria-label="Previous step (Left arrow)" title="Previous (←)" disabled={index === 0}>
          <PrevIcon />
        </button>
        <button
          type="button"
          className="inline-flex h-11 min-w-[96px] items-center justify-center gap-2 rounded-2xl px-4 text-sm font-semibold text-white shadow-soft"
          style={{ background: accent }}
          onClick={onToggle}
          aria-label={playing ? 'Pause (Space)' : 'Play (Space)'}
          disabled={total === 0}
        >
          {playing ? <PauseIcon size={18} /> : <PlayIcon size={18} />}
          {playing ? 'Pause' : 'Play'}
        </button>
        <button type="button" className="icon-btn" onClick={onNext} aria-label="Next step (Right arrow)" title="Next (→)" disabled={index >= total - 1}>
          <NextIcon />
        </button>
        <label className="ml-auto flex items-center gap-2 text-xs text-muted">
          Speed
          <select
            className="h-11 rounded-2xl border border-line bg-surface px-2 font-mono text-sm text-ink"
            value={speed}
            onChange={(e) => onSpeed(Number(e.target.value))}
            aria-label="Playback speed"
          >
            {SPEEDS.map((s) => (
              <option key={s} value={s}>
                {s}×
              </option>
            ))}
          </select>
        </label>
      </div>
    </div>
  );
}
