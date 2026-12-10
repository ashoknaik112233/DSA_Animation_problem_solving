import { useCallback, useEffect, useRef, useState } from 'react';

export const SPEEDS = [0.5, 1, 1.5, 2, 3, 4];
const BASE_MS = 950;

/** Step-through player state. `resetKey` restarts playback (e.g. a new trace). */
export function usePlayer(total: number, resetKey: string, opts: { autoplay?: boolean; onEnd?: () => void } = {}) {
  const [index, setIndex] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [speed, setSpeed] = useState(1);
  const onEnd = useRef(opts.onEnd);
  onEnd.current = opts.onEnd;

  useEffect(() => {
    setIndex(0);
    setPlaying(Boolean(opts.autoplay) && total > 0);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [resetKey]);

  useEffect(() => {
    if (total > 0 && index >= total - 1) onEnd.current?.();
  }, [index, total]);

  useEffect(() => {
    if (!playing) return;
    if (index >= total - 1) {
      setPlaying(false);
      return;
    }
    const t = setTimeout(() => setIndex((i) => Math.min(total - 1, i + 1)), BASE_MS / speed);
    return () => clearTimeout(t);
  }, [playing, index, total, speed]);

  const next = useCallback(() => {
    setPlaying(false);
    setIndex((i) => Math.min(total - 1, i + 1));
  }, [total]);
  const prev = useCallback(() => {
    setPlaying(false);
    setIndex((i) => Math.max(0, i - 1));
  }, []);
  const reset = useCallback(() => {
    setPlaying(false);
    setIndex(0);
  }, []);
  const toggle = useCallback(() => {
    setPlaying((p) => {
      if (!p && index >= total - 1) setIndex(0);
      return !p;
    });
  }, [index, total]);
  const seek = useCallback(
    (i: number) => {
      setPlaying(false);
      setIndex(Math.max(0, Math.min(total - 1, i)));
    },
    [total],
  );

  return { index, playing, speed, setSpeed, next, prev, reset, toggle, seek, setPlaying };
}
