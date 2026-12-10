/**
 * Decide how to draw each local variable, based on its type and name:
 * list/str → array cells with pointer badges, dict/set → chips, stack-like
 * list → stack panel, 2-D list → grid, linked nodes → node graph, and
 * everything else → the variables grid.
 */
import { POINTER_NAMES } from './explain';
import type { Locals, PyValue, Step } from './types';
import { asInt, isNodeLike } from './values';

export type ListValue = PyValue & { k: 'list' };
export type StrValue = PyValue & { k: 'str' };

export interface Pointer {
  name: string;
  index: number;
}

export type View =
  | { kind: 'array'; name: string; value: ListValue | StrValue; pointers: Pointer[]; range: [number, number] | null }
  | { kind: 'grid'; name: string; value: ListValue; cell: [number, number] | null }
  | { kind: 'stack'; name: string; value: ListValue; mode: 'stack' | 'queue' }
  | { kind: 'map'; name: string; value: PyValue & { k: 'dict' | 'set' } }
  | { kind: 'nodes'; names: string[] }
  | { kind: 'vars'; names: string[] };

const PAIRS: [string, string][] = [
  ['left', 'right'],
  ['l', 'r'],
  ['lo', 'hi'],
  ['low', 'high'],
  ['start', 'end'],
  ['slow', 'fast'],
];
const STACK_NAME = /^(stack|stk|st|stack\d|queue|q|dq|deque|frontier|todo)$/i;
const QUEUE_NAME = /^(queue|q|dq|deque|frontier)$/i;
const ROW_NAMES = ['r', 'row', 'i'];
const COL_NAMES = ['c', 'col', 'j'];

export interface TraceAnalysis {
  /** array name → pointer names that index it in the code */
  attach: Map<string, Set<string>>;
  /** lists that behave like a stack or queue somewhere in the trace */
  stackLike: Set<string>;
  /** first sequence parameter of solve() */
  primary: string | null;
  order: string[];
}

function lengthOf(v: PyValue | undefined): number | null {
  if (!v) return null;
  if (v.k === 'list') return v.items.length + (v.more ?? 0);
  if (v.k === 'str') return v.v.length;
  return null;
}

export function isGrid(v: PyValue): boolean {
  return v.k === 'list' && v.items.length > 0 && v.items.every((x) => x.k === 'list') && v.items.some((x) => x.k === 'list' && x.items.length > 1);
}

/** Look at the code and the whole trace once. */
export function analyseTrace(code: string, steps: Step[], params: string[] = []): TraceAnalysis {
  const attach = new Map<string, Set<string>>();
  const add = (arr: string, ptr: string) => {
    if (!attach.has(arr)) attach.set(arr, new Set());
    attach.get(arr)!.add(ptr);
  };
  // arr[ ... ptr ... ] with no nested brackets
  for (const m of code.matchAll(/\b([A-Za-z_]\w*)\[([^[\]]*)\]/g)) {
    for (const w of m[2].match(/[A-Za-z_]\w*/g) ?? []) if (POINTER_NAMES.has(w)) add(m[1], w);
  }
  // for i, x in enumerate(arr)
  for (const m of code.matchAll(/for\s+([A-Za-z_]\w*)\s*,\s*[A-Za-z_]\w*\s+in\s+enumerate\(\s*([A-Za-z_]\w*)/g)) add(m[2], m[1]);
  // pair partners follow each other: if `right` indexes s, so does `left`
  for (const set of attach.values()) {
    for (const [a, b] of PAIRS) {
      if (set.has(a)) set.add(b);
      if (set.has(b)) set.add(a);
    }
  }

  const stackLike = new Set<string>();
  const lastLen = new Map<string, number>();
  const grew = new Set<string>();
  const order: string[] = [];
  const seenNames = new Set<string>();
  for (const s of steps) {
    for (const [name, v] of Object.entries(s.locals)) {
      if (!seenNames.has(name)) {
        seenNames.add(name);
        order.push(name);
      }
      if (v.k !== 'list') continue;
      const len = v.items.length;
      const prev = lastLen.get(`${s.frame}:${name}`);
      if (prev !== undefined) {
        if (len > prev) grew.add(name);
        if (len < prev && grew.has(name)) stackLike.add(name);
      }
      lastLen.set(`${s.frame}:${name}`, len);
    }
  }
  const first = steps[0]?.before ?? steps[0]?.locals ?? {};
  const primary = params.find((p) => first[p]?.k === 'list' || first[p]?.k === 'str') ?? null;
  const paramOrder = params.filter((p) => seenNames.has(p));
  return { attach, stackLike, primary, order: [...paramOrder, ...order.filter((n) => !paramOrder.includes(n))] };
}

function pointersFor(name: string, value: PyValue, locals: Locals, a: TraceAnalysis): { pointers: Pointer[]; range: [number, number] | null } {
  const len = lengthOf(value) ?? 0;
  const attached = a.attach.get(name);
  const anyAttached = new Set([...a.attach.values()].flatMap((s) => [...s]));
  const pointers: Pointer[] = [];
  for (const [p, v] of Object.entries(locals)) {
    if (!POINTER_NAMES.has(p)) continue;
    const idx = asInt(v);
    if (idx === null || idx < 0 || idx >= len) continue;
    const ok = attached?.has(p) || (!anyAttached.has(p) && name === a.primary);
    if (ok) pointers.push({ name: p, index: idx });
  }
  let range: [number, number] | null = null;
  for (const [x, y] of PAIRS) {
    const px = pointers.find((p) => p.name === x);
    const py = pointers.find((p) => p.name === y);
    if (px && py && px.index <= py.index && x !== 'slow') range = [px.index, py.index];
  }
  return { pointers, range };
}

export function planViews(locals: Locals, analysis: TraceAnalysis): View[] {
  const views: View[] = [];
  const scalars: string[] = [];
  const nodes: string[] = [];
  const names = [...analysis.order.filter((n) => n in locals), ...Object.keys(locals).filter((n) => !analysis.order.includes(n))];
  for (const name of names) {
    const v = locals[name];
    if (isNodeLike(v)) {
      nodes.push(name);
    } else if (v.k === 'list' && isGrid(v)) {
      const ri = ROW_NAMES.map((n) => asInt(locals[n])).find((x) => x !== null && x !== undefined) ?? null;
      const ci = COL_NAMES.map((n) => asInt(locals[n])).find((x) => x !== null && x !== undefined) ?? null;
      views.push({ kind: 'grid', name, value: v as ListValue, cell: ri !== null && ci !== null ? [ri, ci] : null });
    } else if (v.k === 'list' && (STACK_NAME.test(name) || v.py === 'deque' || analysis.stackLike.has(name))) {
      views.push({ kind: 'stack', name, value: v, mode: QUEUE_NAME.test(name) || v.py === 'deque' ? 'queue' : 'stack' });
    } else if ((v.k === 'list' && v.py !== 'tuple' && v.items.length > 0) || (v.k === 'list' && v.py === 'tuple' && v.items.length > 3)) {
      views.push({ kind: 'array', name, value: v, ...pointersFor(name, v, locals, analysis) });
    } else if (v.k === 'str' && v.v.length >= 2 && v.v.length <= 60 && (analysis.attach.has(name) || name === analysis.primary)) {
      views.push({ kind: 'array', name, value: v, ...pointersFor(name, v, locals, analysis) });
    } else if (v.k === 'dict' || v.k === 'set') {
      views.push({ kind: 'map', name, value: v });
    } else {
      scalars.push(name);
    }
  }
  if (nodes.length) views.unshift({ kind: 'nodes', names: nodes });
  if (scalars.length) views.push({ kind: 'vars', names: scalars });
  return views;
}
