import type { LevelKey } from './types';

export interface ProblemProgress {
  levels: Partial<Record<LevelKey, boolean>>;
  solved?: boolean;
  bookmarked?: boolean;
  updatedAt: number;
}
export type ProgressMap = Record<string, ProblemProgress>;

const KEY = 'codeflow:progress';
const LAST_KEY = 'codeflow:last';
const listeners = new Set<() => void>();
let cache: ProgressMap | null = null;

function read(): ProgressMap {
  if (cache) return cache;
  try {
    const raw = localStorage.getItem(KEY);
    const parsed: unknown = raw ? JSON.parse(raw) : {};
    cache = parsed && typeof parsed === 'object' ? (parsed as ProgressMap) : {};
  } catch {
    cache = {};
  }
  return cache;
}

function write(next: ProgressMap) {
  cache = next;
  try {
    localStorage.setItem(KEY, JSON.stringify(next));
  } catch {
    /* storage full or disabled: keep in memory */
  }
  listeners.forEach((l) => l());
}

if (typeof window !== 'undefined') {
  window.addEventListener('storage', (e) => {
    if (e.key === KEY) {
      cache = null;
      listeners.forEach((l) => l());
    }
  });
}

export const progressStore = {
  subscribe(listener: () => void) {
    listeners.add(listener);
    return () => listeners.delete(listener);
  },
  getSnapshot: read,
  update(slug: string, fn: (p: ProblemProgress) => ProblemProgress) {
    const all = read();
    const current = all[slug] ?? { levels: {}, updatedAt: 0 };
    write({ ...all, [slug]: { ...fn({ ...current, levels: { ...current.levels } }), updatedAt: Date.now() } });
  },
  completeLevel(slug: string, level: LevelKey) {
    if (read()[slug]?.levels[level]) return;
    this.update(slug, (p) => ({ ...p, levels: { ...p.levels, [level]: true } }));
  },
  toggleSolved(slug: string) {
    this.update(slug, (p) => ({ ...p, solved: !isSolved(p) }));
  },
  toggleBookmark(slug: string) {
    this.update(slug, (p) => ({ ...p, bookmarked: !p.bookmarked }));
  },
  reset() {
    write({});
  },
  /** Re-read storage (after a restore) and tell every view. */
  reload() {
    cache = null;
    listeners.forEach((l) => l());
  },
  setLast(slug: string) {
    try {
      localStorage.setItem(LAST_KEY, slug);
    } catch {
      /* ignore */
    }
  },
  getLast(): string | null {
    try {
      return localStorage.getItem(LAST_KEY);
    } catch {
      return null;
    }
  },
};

export function isSolved(p: ProblemProgress | undefined): boolean {
  if (!p) return false;
  if (p.solved !== undefined) return p.solved;
  return Boolean(p.levels.brute && p.levels.better && p.levels.optimal);
}

export function levelCount(p: ProblemProgress | undefined): number {
  if (!p) return 0;
  return (['brute', 'better', 'optimal'] as const).filter((l) => p.levels[l]).length;
}
