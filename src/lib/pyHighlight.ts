export type TokenKind = 'kw' | 'builtin' | 'str' | 'num' | 'comment' | 'def' | 'op' | 'text';
export interface Token {
  kind: TokenKind;
  text: string;
}

const KEYWORDS = new Set(
  'and as assert break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield None True False'.split(' '),
);
const BUILTINS = new Set(
  'abs all any bool dict enumerate filter float int len list map max min ord chr print range reversed set sorted str sum tuple zip isinstance'.split(' '),
);
const RE = /(#.*$)|("(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')|(\b\d+(?:\.\d+)?\b)|([A-Za-z_]\w*)|([^\sA-Za-z_\d'"#]+)|(\s+)/g;

export function tokenize(line: string): Token[] {
  const out: Token[] = [];
  let prevWord = '';
  for (const m of line.matchAll(RE)) {
    const [text, comment, str, num, word, op] = m;
    if (comment) out.push({ kind: 'comment', text });
    else if (str) out.push({ kind: 'str', text });
    else if (num) out.push({ kind: 'num', text });
    else if (word) {
      const kind: TokenKind = prevWord === 'def' || prevWord === 'class' ? 'def' : KEYWORDS.has(word) ? 'kw' : BUILTINS.has(word) ? 'builtin' : 'text';
      out.push({ kind, text });
      prevWord = word;
      continue;
    } else if (op) out.push({ kind: 'op', text });
    else out.push({ kind: 'text', text });
    if (!/^\s+$/.test(text)) prevWord = '';
  }
  return out;
}

export const TOKEN_CLASS: Record<TokenKind, string> = {
  kw: 'text-violet-600 dark:text-violet-300',
  builtin: 'text-sky-700 dark:text-sky-300',
  str: 'text-emerald-700 dark:text-emerald-300',
  num: 'text-amber-700 dark:text-amber-300',
  comment: 'text-muted italic',
  def: 'text-pink-600 dark:text-pink-300 font-semibold',
  op: 'text-muted',
  text: '',
};

export const CASES_MARKER = /^#\s*-{2,}\s*cases\s*-{2,}/;

/** Number of lines that belong to the solution (everything before the cases marker). */
export function solutionLineCount(lines: string[]): number {
  let end = lines.findIndex((l) => CASES_MARKER.test(l.trim()));
  if (end < 0) end = lines.length;
  while (end > 0 && !lines[end - 1].trim()) end--;
  return end;
}

/** Parse "# Time: O(n)" / "# Space: O(1)" from the header comment. */
export function parseComplexity(code: string): { time?: string; space?: string; idea?: string } {
  const time = /^#\s*Time:\s*(.+)$/m.exec(code)?.[1]?.trim();
  const space = /^#\s*Space:\s*(.+)$/m.exec(code)?.[1]?.trim();
  const idea = /^#\s*(?:Brute force|Brute|Better|Optimal)\s*:\s*(.+)$/m.exec(code)?.[1]?.trim();
  return { time, space, idea };
}
