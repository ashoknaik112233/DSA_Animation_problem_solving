import type { ProblemSummary, Topic } from './types';

export function normalise(s: string) {
  return s.toLowerCase().normalize('NFKD').replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim();
}

/** Higher is better; 0 means no match. */
export function scoreText(query: string, text: string): number {
  const q = normalise(query);
  if (!q) return 1;
  const t = normalise(text);
  if (t === q) return 100;
  if (t.startsWith(q)) return 80;
  const idx = t.indexOf(q);
  if (idx >= 0) return t[idx - 1] === ' ' ? 65 : 50;
  const words = q.split(' ');
  if (words.every((w) => t.includes(w))) return 40;
  // subsequence match ("lsrc" -> "longest substring ... repeating characters")
  let i = 0;
  for (const ch of t) if (ch === q[i]) i++;
  return i === q.length ? 15 : 0;
}

export function scoreProblem(query: string, p: ProblemSummary): number {
  const q = query.trim();
  if (/^#?\d+$/.test(q)) {
    const n = Number(q.replace('#', ''));
    if (p.id === n) return 120;
    return String(p.id).startsWith(String(n)) ? 30 : 0;
  }
  const s = Math.max(scoreText(q, p.title), p.pattern ? scoreText(q, p.pattern) * 0.6 : 0);
  if (!s) return 0;
  return s + (p.hasContent ? 8 : 0) + (p.core ? 3 : 0);
}

export function scoreTopic(query: string, t: Topic): number {
  return Math.max(scoreText(query, t.name), scoreText(query, t.slug.replace(/-/g, ' ')) * 0.9);
}

export function allPatterns(problems: ProblemSummary[]) {
  const counts = new Map<string, number>();
  for (const p of problems) if (p.pattern) counts.set(p.pattern, (counts.get(p.pattern) ?? 0) + 1);
  return [...counts.entries()].map(([name, count]) => ({ name, count })).sort((a, b) => b.count - a.count);
}
