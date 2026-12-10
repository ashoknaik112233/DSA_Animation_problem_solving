/**
 * Pure helpers that read the markdown of a problem: answer sections, the
 * examples of a question, and the hints shown before the answer. Kept free of
 * React so they can be unit-tested.
 */

/** Split markdown into sections by `## ` headings. */
export function splitSections(md: string): { heading: string; body: string }[] {
  const out: { heading: string; body: string }[] = [];
  let current: { heading: string; body: string[] } | null = null;
  for (const line of md.split('\n')) {
    const m = /^##\s+(.+?)\s*$/.exec(line);
    if (m) {
      if (current) out.push({ heading: current.heading, body: current.body.join('\n').trim() });
      current = { heading: m[1], body: [] };
    } else if (current) current.body.push(line);
    else if (line.trim()) current = { heading: '', body: [line] };
  }
  if (current) out.push({ heading: current.heading, body: current.body.join('\n').trim() });
  return out;
}

export interface Example {
  title: string;
  rows: { label: string; text: string }[];
}

const ROW = /^(Input|Output|Why|Explanation|Note)\s*:\s*(.*)$/i;

/** Pull "### Examples" out of a question: `**Example N**` blocks with `Input:` / `Output:` / `Why:` lines. */
export function splitExamples(md: string): { before: string; examples: Example[]; after: string } | null {
  const start = /^###\s+Examples?\s*$/im.exec(md);
  if (!start) return null;
  const bodyStart = start.index + start[0].length;
  const next = /^#{2,3}\s+/m.exec(md.slice(bodyStart));
  const bodyEnd = next ? bodyStart + next.index : md.length;
  const body = md.slice(bodyStart, bodyEnd);

  const examples: Example[] = [];
  let current: Example | null = null;
  for (const raw of body.split('\n')) {
    const line = raw.trim();
    if (!line) continue;
    const head = /^\*\*(Example\s*\d*)\*\*\s*:?\s*$/i.exec(line);
    if (head) {
      current = { title: head[1], rows: [] };
      examples.push(current);
      continue;
    }
    if (!current) return null; // text before the first example: not our format
    const row = ROW.exec(line);
    if (row) current.rows.push({ label: row[1][0].toUpperCase() + row[1].slice(1).toLowerCase(), text: row[2] });
    else if (current.rows.length) current.rows[current.rows.length - 1].text += ` ${line}`;
    // An unlabelled first line ("Same flights, `k = 2`") describes the input.
    else current.rows.push({ label: 'Input', text: line });
  }
  if (!examples.length || examples.some((e) => !e.rows.length)) return null;
  return { before: md.slice(0, start.index), examples, after: md.slice(bodyEnd) };
}

export interface Hint {
  title: string;
  body: string;
}

/**
 * Hints shown before the full answer, from least to most revealing. They are
 * taken from text every problem already has: its pattern name, then the
 * brute-force idea, then the key insight (the answer's "Intuition").
 */
export function buildHints(answer: string, pattern?: string): Hint[] {
  const sections = splitSections(answer);
  const find = (prefix: string) => sections.find((s) => s.heading.toLowerCase().startsWith(prefix))?.body.trim();
  const hints: Hint[] = [];
  if (pattern) hints.push({ title: 'The pattern', body: `This problem is solved with **${pattern}**.` });
  const brute = find('brute force');
  if (brute) hints.push({ title: 'A first approach', body: brute });
  const intuition = find('intuition');
  if (intuition) hints.push({ title: 'The key insight', body: intuition });
  return hints;
}
