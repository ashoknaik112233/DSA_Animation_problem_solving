/**
 * Helpers for "Your code": turning what a learner types into something the
 * tracer can run against the problem's own test cases.
 *
 * The learner's code always comes first in the traced file, so the line
 * numbers in errors and highlights match the editor exactly. Everything else
 * (imports, helper classes, a LeetCode-style wrapper) goes into the untraced
 * prelude, and the test cases follow the learner's code.
 */

const CASES_MARKER = '# ---- cases ----';
const STORAGE_PREFIX = 'codeflow:code:';

/** Names LeetCode makes available without an import. */
const COMMON_IMPORTS = [
  'from typing import *',
  'import collections, heapq, math, bisect, itertools, functools, string, re',
  'from collections import defaultdict, Counter, deque, OrderedDict',
  'from heapq import heappush, heappop, heapify, heappushpop, nlargest, nsmallest',
  'from functools import lru_cache, cache, reduce',
  'from itertools import accumulate, combinations, permutations, product',
  'from bisect import bisect_left, bisect_right, insort',
  'from math import inf, gcd, sqrt, ceil, floor',
].join('\n');

/** Split a solution file into the part above the cases marker and the harness from the marker on. */
export function splitHarness(source: string): { solution: string; harness: string } {
  const at = source.indexOf(CASES_MARKER);
  if (at < 0) return { solution: source, harness: '' };
  return { solution: source.slice(0, at).replace(/\s+$/, '') + '\n', harness: source.slice(at) };
}

/** Top-level classes in a solution (ListNode, TreeNode, Node…), except Solution itself. */
export function helperClasses(solution: string): { name: string; source: string }[] {
  const lines = solution.split('\n');
  const out: { name: string; source: string }[] = [];
  for (let i = 0; i < lines.length; i++) {
    const m = /^class\s+([A-Za-z_]\w*)/.exec(lines[i]);
    if (!m || m[1] === 'Solution') continue;
    let j = i + 1;
    while (j < lines.length && (lines[j].trim() === '' || /^\s/.test(lines[j]))) j++;
    out.push({ name: m[1], source: lines.slice(i, j).join('\n').replace(/\s+$/, '') });
    i = j - 1;
  }
  return out;
}

/** The method a LeetCode-style `class Solution` exposes, if the code has no top-level solve(). */
export function solutionMethod(code: string): string | null {
  if (/^def\s+solve\s*\(/m.test(code)) return null;
  const cls = /^class\s+Solution\b.*$/m.exec(code);
  if (!cls) return null;
  const rest = code.slice(cls.index + cls[0].length).split('\n');
  for (const line of rest) {
    if (/^\S/.test(line)) break; // left the class body
    const m = /^\s+def\s+([A-Za-z]\w*)\s*\(\s*self\b/.exec(line);
    if (m) return m[1];
  }
  return null;
}

/** Build the traced file and its prelude from the learner's code and the brute-force file. */
export function buildRun(userCode: string, bruteSource: string, params: string[]): { code: string; prelude: string } {
  const { solution, harness } = splitHarness(bruteSource);
  const body = userCode.replace(/\s+$/, '');
  const prelude: string[] = [COMMON_IMPORTS];
  for (const h of helperClasses(solution)) {
    // A learner's own definition (it runs later) wins over ours.
    prelude.push(h.source);
  }
  const method = solutionMethod(body);
  if (method) {
    const args = params.join(', ');
    prelude.push(`def solve(${args}):\n    return Solution().${method}(${args})`);
  }
  return { code: `${body}\n\n\n${harness}`, prelude: prelude.join('\n\n\n') + '\n' };
}

/** A blank starting point with the right parameter names. */
export function starterCode(params: string[]): string {
  const args = params.length ? params.join(', ') : '...';
  return [
    '# Write your solution, then press Run (Ctrl + Enter).',
    '# A LeetCode-style "class Solution" works too.',
    '',
    `def solve(${args}):`,
    '    pass',
    '',
  ].join('\n');
}

/** The solution part of a built-in file, ready to edit. */
export function editableFrom(source: string): string {
  return splitHarness(source).solution;
}

/** Python error messages mention the internal file name; drop it. */
export function cleanMessage(message: string): string {
  return message.replace(/\s*\(<solution>, line \d+\)/g, '').replace(/File "<solution>", /g, '');
}

export const userCodeStore = {
  get(slug: string): string | null {
    try {
      return localStorage.getItem(STORAGE_PREFIX + slug);
    } catch {
      return null;
    }
  },
  set(slug: string, code: string) {
    try {
      localStorage.setItem(STORAGE_PREFIX + slug, code);
    } catch {
      /* storage full or blocked: the code simply is not kept */
    }
  },
  clear(slug: string) {
    try {
      localStorage.removeItem(STORAGE_PREFIX + slug);
    } catch {
      /* ignore */
    }
  },
};
