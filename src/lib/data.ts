import type { LevelKey, Notes, ProblemContent, ProblemMeta, ProblemSummary, Topic } from './types';

// BASE_URL is '/' on the site and './' in the self-contained preview build.
const BASE = `${import.meta.env.BASE_URL}data`;
// Hosts that refuse to serve .py files get the solutions as .py.txt instead.
const PY_EXT = (import.meta.env.VITE_PY_EXT as string | undefined) || '.py';
// The preview build packs each problem's files into one data/problems/<slug>.json.
const PACKED = import.meta.env.VITE_PACKED_PROBLEMS === '1';

async function getJSON<T>(url: string): Promise<T> {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`${res.status} loading ${url}`);
  const type = res.headers.get('content-type') ?? '';
  if (type.includes('text/html')) throw new Error(`Not found: ${url}`);
  return (await res.json()) as T;
}

async function getText(url: string): Promise<string> {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`${res.status} loading ${url}`);
  const type = res.headers.get('content-type') ?? '';
  if (type.includes('text/html')) throw new Error(`Not found: ${url}`);
  return res.text();
}

let indexPromise: Promise<{ problems: ProblemSummary[]; topics: Topic[] }> | null = null;

export function loadIndex() {
  if (!indexPromise) {
    indexPromise = Promise.all([
      getJSON<ProblemSummary[]>(`${BASE}/index.json`),
      getJSON<Topic[]>(`${BASE}/topics.json`),
    ]).then(([problems, topics]) => ({ problems, topics: [...topics].sort((a, b) => a.order - b.order) }));
    indexPromise.catch(() => {
      indexPromise = null;
    });
  }
  return indexPromise;
}

const problemCache = new Map<string, Promise<ProblemContent>>();

export function loadProblem(slug: string): Promise<ProblemContent> {
  let p = problemCache.get(slug);
  if (!p && PACKED) {
    p = getJSON<ProblemContent>(`${BASE}/problems/${encodeURIComponent(slug)}.json`);
    p.catch(() => problemCache.delete(slug));
    problemCache.set(slug, p);
  }
  if (!p) {
    const dir = `${BASE}/problems/${encodeURIComponent(slug)}`;
    const level = (l: LevelKey) => getText(`${dir}/${l}${PY_EXT}`);
    p = Promise.all([
      getJSON<ProblemMeta>(`${dir}/meta.json`),
      getText(`${dir}/question.md`),
      getText(`${dir}/answer.md`),
      level('brute'),
      level('better'),
      level('optimal'),
      getJSON<Notes>(`${dir}/notes.json`).catch(() => ({}) as Notes),
    ]).then(([meta, question, answer, brute, better, optimal, notes]) => ({
      meta,
      question,
      answer,
      code: { brute, better, optimal },
      notes,
    }));
    p.catch(() => problemCache.delete(slug));
    problemCache.set(slug, p);
  }
  return p;
}
