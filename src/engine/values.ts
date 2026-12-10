import type { PyValue } from './types';

export function isScalar(v: PyValue): boolean {
  return v.k === 'none' || v.k === 'bool' || v.k === 'int' || v.k === 'float' || (v.k === 'str' && v.v.length <= 40);
}

export function asInt(v: PyValue | undefined): number | null {
  if (!v || v.k !== 'int' || typeof v.v !== 'number') return null;
  return v.v;
}

export function same(a: PyValue | undefined, b: PyValue | undefined): boolean {
  if (a === b) return true;
  if (!a || !b) return false;
  return JSON.stringify(a) === JSON.stringify(b);
}

function quote(s: string) {
  return s.includes("'") && !s.includes('"') ? `"${s}"` : `'${s.replace(/'/g, "\\'")}'`;
}

function fmtFloat(v: number | string) {
  if (typeof v === 'string') return v;
  if (Number.isInteger(v)) return `${v}.0`;
  return String(Number(v.toPrecision(10)));
}

/** Python-like repr, shortened to roughly `max` characters. */
export function repr(v: PyValue | undefined, max = 80): string {
  if (!v) return '';
  const out = reprInner(v, max);
  return out.length > max ? `${out.slice(0, max - 1)}…` : out;
}

function reprInner(v: PyValue, max: number): string {
  switch (v.k) {
    case 'none':
      return 'None';
    case 'bool':
      return v.v ? 'True' : 'False';
    case 'int':
      return String(v.v);
    case 'float':
      return fmtFloat(v.v);
    case 'str':
      return quote(v.v) + (v.more ? '…' : '');
    case 'list': {
      const inner = joinItems(v.items.map((x) => reprInner(x, max)), max, v.more);
      if (v.py === 'tuple') return v.items.length === 1 ? `(${inner},)` : `(${inner})`;
      if (v.py === 'deque') return `deque([${inner}])`;
      return `[${inner}]`;
    }
    case 'set':
      return v.items.length ? `{${joinItems(v.items.map((x) => reprInner(x, max)), max, v.more)}}` : 'set()';
    case 'dict': {
      const inner = joinItems(v.entries.map(([a, b]) => `${reprInner(a, max)}: ${reprInner(b, max)}`), max, v.more);
      return v.py === 'dict' ? `{${inner}}` : `${v.py}({${inner}})`;
    }
    case 'obj': {
      const val = v.fields.val;
      return val ? `${v.py}(${reprInner(val, max)})` : `${v.py}(…)`;
    }
    case 'ref':
      return `${v.py}#${String(v.id).slice(-3)}`;
    case 'other':
      return v.repr;
  }
}

function joinItems(parts: string[], max: number, more?: number) {
  let out = '';
  for (let i = 0; i < parts.length; i++) {
    const next = (i ? ', ' : '') + parts[i];
    if (out.length + next.length > max) return `${out}, …`;
    out += next;
  }
  return more ? `${out}, …+${more}` : out;
}

/** Short label for a cell (array item, grid cell, chip). */
export function cellText(v: PyValue): string {
  if (v.k === 'str') return v.v.length <= 12 ? v.v : `${v.v.slice(0, 11)}…`;
  return repr(v, 14);
}

export function isNodeLike(v: PyValue): boolean {
  if (v.k === 'ref') return true;
  return v.k === 'obj' && 'val' in v.fields && ('next' in v.fields || 'left' in v.fields || 'right' in v.fields);
}
