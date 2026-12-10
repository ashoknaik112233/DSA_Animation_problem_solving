import { motion } from 'framer-motion';
import type { Locals, PyValue } from '../engine/types';
import { cellText } from '../engine/values';
import { pointerBadge } from './colors';

interface GNode {
  id: number;
  label: string;
  next?: number;
  left?: number;
  right?: number;
}

function collect(v: PyValue, nodes: Map<number, GNode>): number | undefined {
  if (v.k === 'ref') return v.id;
  if (v.k !== 'obj') return undefined;
  if (!nodes.has(v.id)) {
    const n: GNode = { id: v.id, label: v.fields.val ? cellText(v.fields.val) : v.py };
    nodes.set(v.id, n);
    for (const f of ['next', 'left', 'right'] as const) {
      const child = v.fields[f];
      if (child) n[f] = collect(child, nodes);
    }
  }
  return v.id;
}

const BOX = 44;
const GAP = 34;

export function NodeGraphView({ names, locals }: { names: string[]; locals: Locals }) {
  const nodes = new Map<number, GNode>();
  const pointers = new Map<number, string[]>();
  for (const name of names) {
    const id = collect(locals[name], nodes);
    if (id !== undefined) pointers.set(id, [...(pointers.get(id) ?? []), name]);
  }
  const isTree = [...nodes.values()].some((n) => n.left !== undefined || n.right !== undefined);
  const referenced = new Set<number>();
  for (const n of nodes.values()) for (const c of [n.next, n.left, n.right]) if (c !== undefined) referenced.add(c);
  const roots = [...nodes.values()].filter((n) => !referenced.has(n.id));
  if (roots.length === 0 && nodes.size) roots.push([...nodes.values()][0]); // a cycle

  // positions
  const pos = new Map<number, { x: number; y: number }>();
  if (isTree) {
    let col = 0;
    for (const root of roots) {
      const walk = (id: number | undefined, depth: number) => {
        if (id === undefined || pos.has(id)) return;
        const n = nodes.get(id);
        if (!n) return;
        walk(n.left, depth + 1);
        pos.set(id, { x: col++ * (BOX + 8), y: depth * (BOX + GAP) });
        walk(n.right, depth + 1);
      };
      walk(root.id, 0);
      col += 1;
    }
  } else {
    roots.forEach((root, row) => {
      let id: number | undefined = root.id;
      let x = 0;
      while (id !== undefined && !pos.has(id)) {
        pos.set(id, { x: x++ * (BOX + GAP), y: row * (BOX + 46) });
        id = nodes.get(id)?.next;
      }
    });
  }
  const width = Math.max(0, ...[...pos.values()].map((p) => p.x)) + BOX + 16;
  const height = Math.max(0, ...[...pos.values()].map((p) => p.y)) + BOX + 30;
  const edges: { from: number; to: number }[] = [];
  for (const n of nodes.values()) for (const c of [n.next, n.left, n.right]) if (c !== undefined && pos.has(c)) edges.push({ from: n.id, to: c });

  return (
    <section className="rounded-2xl border border-line bg-bg/60 p-3" aria-label={`Linked nodes: ${names.join(', ')}`}>
      <h4 className="mb-2 text-xs font-semibold uppercase tracking-wider text-muted">{isTree ? 'Tree' : 'Linked list'}</h4>
      <div className="overflow-x-auto">
        <div className="relative" style={{ width, height: height + 22, paddingTop: 22 }}>
          <svg className="absolute left-0 top-[22px] overflow-visible" width={width} height={height} aria-hidden="true">
            <defs>
              <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
                <path d="M 0 0 L 10 5 L 0 10 z" className="fill-muted" />
              </marker>
            </defs>
            {edges.map((e) => {
              const a = pos.get(e.from)!;
              const b = pos.get(e.to)!;
              const back = !isTree && b.x <= a.x;
              const x1 = a.x + BOX / 2;
              const y1 = a.y + BOX / 2;
              const x2 = b.x + BOX / 2;
              const y2 = b.y + BOX / 2;
              const dx = x2 - x1;
              const dy = y2 - y1;
              const len = Math.hypot(dx, dy) || 1;
              const r = BOX / 2 + 2;
              return back ? (
                <path key={`${e.from}-${e.to}`} d={`M ${x1} ${a.y + BOX} C ${x1} ${a.y + BOX + 30}, ${x2} ${b.y + BOX + 30}, ${x2} ${b.y + BOX + 2}`} fill="none" className="stroke-muted" strokeWidth={1.5} markerEnd="url(#arrow)" />
              ) : (
                <line key={`${e.from}-${e.to}`} x1={x1 + (dx / len) * r} y1={y1 + (dy / len) * r} x2={x2 - (dx / len) * r} y2={y2 - (dy / len) * r} className="stroke-muted" strokeWidth={1.5} markerEnd="url(#arrow)" />
              );
            })}
          </svg>
          {[...nodes.values()].map((n) => {
            const p = pos.get(n.id);
            if (!p) return null;
            const ptrs = pointers.get(n.id) ?? [];
            return (
              <motion.div key={n.id} layout className="absolute" style={{ left: p.x, top: p.y + 22, width: BOX }}>
                <div className="absolute bottom-full mb-1 flex w-full flex-col-reverse items-center gap-0.5">
                  {ptrs.map((name) => (
                    <motion.span key={name} layoutId={`node-ptr-${name}`} className={`rounded-md px-1.5 font-mono text-[11px] font-semibold ${pointerBadge(name)}`}>
                      {name}
                    </motion.span>
                  ))}
                </div>
                <div className={`flex items-center justify-center rounded-full border-2 font-mono text-sm ${ptrs.length ? 'border-brand bg-brand/10' : 'border-line bg-surface'}`} style={{ width: BOX, height: BOX }}>
                  {n.label}
                </div>
              </motion.div>
            );
          })}
          {nodes.size === 0 && <p className="font-mono text-sm text-muted">None</p>}
        </div>
      </div>
    </section>
  );
}
