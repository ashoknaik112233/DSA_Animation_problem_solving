import type { Locals, PyValue, Step } from './types';
import { same } from './values';

export interface VarChange {
  name: string;
  kind: 'added' | 'changed' | 'removed';
  before?: PyValue;
  after?: PyValue;
  /** list: indexes whose value changed (same length) */
  indices?: number[];
  /** list: items appended at the end */
  appended?: PyValue[];
  /** list: items removed from the end */
  popped?: PyValue[];
  /** list/deque: items removed from the front */
  poppedFront?: PyValue[];
  /** dict: keys added or changed */
  keys?: { key: PyValue; value: PyValue; added: boolean }[];
  /** dict: keys removed */
  removedKeys?: PyValue[];
  /** set: added / removed members */
  added?: PyValue[];
  removed?: PyValue[];
}

function key(v: PyValue) {
  return JSON.stringify(v);
}

function listChange(name: string, a: PyValue & { k: 'list' }, b: PyValue & { k: 'list' }): VarChange {
  const ch: VarChange = { name, kind: 'changed', before: a, after: b };
  const ai = a.items;
  const bi = b.items;
  if (bi.length > ai.length && ai.every((x, i) => same(x, bi[i]))) ch.appended = bi.slice(ai.length);
  else if (bi.length < ai.length && bi.every((x, i) => same(x, ai[i]))) ch.popped = ai.slice(bi.length);
  else if (bi.length < ai.length && bi.every((x, i) => same(x, ai[i + ai.length - bi.length]))) ch.poppedFront = ai.slice(0, ai.length - bi.length);
  else if (bi.length === ai.length) ch.indices = bi.map((x, i) => (same(x, ai[i]) ? -1 : i)).filter((i) => i >= 0);
  return ch;
}

export function diffValue(name: string, a: PyValue | undefined, b: PyValue | undefined): VarChange | null {
  if (a === undefined && b === undefined) return null;
  if (a === undefined) return { name, kind: 'added', after: b };
  if (b === undefined) return { name, kind: 'removed', before: a };
  if (same(a, b)) return null;
  if (a.k === 'list' && b.k === 'list') return listChange(name, a, b);
  if (a.k === 'dict' && b.k === 'dict') {
    const before = new Map(a.entries.map(([k, v]) => [key(k), v] as const));
    const after = new Set(b.entries.map(([k]) => key(k)));
    return {
      name,
      kind: 'changed',
      before: a,
      after: b,
      keys: b.entries.filter(([k, v]) => !same(before.get(key(k)), v)).map(([k, v]) => ({ key: k, value: v, added: !before.has(key(k)) })),
      removedKeys: a.entries.filter(([k]) => !after.has(key(k))).map(([k]) => k),
    };
  }
  if (a.k === 'set' && b.k === 'set') {
    const as = new Set(a.items.map(key));
    const bs = new Set(b.items.map(key));
    return { name, kind: 'changed', before: a, after: b, added: b.items.filter((x) => !as.has(key(x))), removed: a.items.filter((x) => !bs.has(key(x))) };
  }
  return { name, kind: 'changed', before: a, after: b };
}

export function diffLocals(prev: Locals | undefined, next: Locals): Record<string, VarChange> {
  const out: Record<string, VarChange> = {};
  if (!prev) return out;
  const names = new Set([...Object.keys(prev), ...Object.keys(next)]);
  for (const n of names) {
    const c = diffValue(n, prev[n], next[n]);
    if (c) out[n] = c;
  }
  return out;
}

/** The latest earlier step that belongs to the same function call. */
export function previousInFrame(steps: Step[], index: number): Step | undefined {
  const frame = steps[index]?.frame;
  for (let j = index - 1; j >= 0; j--) if (steps[j].frame === frame) return steps[j];
  return undefined;
}

export function nextInFrame(steps: Step[], index: number): Step | undefined {
  const frame = steps[index]?.frame;
  for (let j = index + 1; j < steps.length; j++) if (steps[j].frame === frame) return steps[j];
  return undefined;
}

/** Changes made by step `index` (compared with the previous step of the same call). */
export function changesAt(steps: Step[], index: number): Record<string, VarChange> {
  const step = steps[index];
  if (!step) return {};
  const prev = previousInFrame(steps, index);
  // first step of a call: compare with the arguments it was called with
  const before = prev ? prev.locals : step.before;
  return diffLocals(before, step.locals);
}
