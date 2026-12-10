import { motion } from 'framer-motion';
import { useMemo } from 'react';
import { changesAt } from '../engine/diff';
import { planViews, type TraceAnalysis } from '../engine/layout';
import type { Step } from '../engine/types';
import { repr } from '../engine/values';
import { ArrayView } from './ArrayView';
import { GridView } from './GridView';
import { MapView } from './MapView';
import { NodeGraphView } from './NodeGraphView';
import { StackView } from './StackView';
import { VarsView } from './VarsView';

/** Draws the state after one step, choosing a visualiser per variable. */
export function StepView({ steps, index, analysis }: { steps: Step[]; index: number; analysis: TraceAnalysis }) {
  const step = steps[index];
  const changes = useMemo(() => changesAt(steps, index), [steps, index]);
  const views = useMemo(() => (step ? planViews(step.locals, analysis) : []), [step, analysis]);
  if (!step) return null;

  return (
    <div className="flex flex-col gap-2.5">
      {step.stack.length > 1 && (
        <div className="flex flex-wrap items-center gap-1 text-xs" aria-label="Call stack">
          <span className="mr-1 font-semibold uppercase tracking-wider text-muted">Call stack</span>
          {step.stack.map((s, i) => (
            <span key={i} className={`rounded-lg border px-2 py-1 font-mono ${i === step.stack.length - 1 ? 'border-brand bg-brand/10 text-ink' : 'border-line text-muted'}`}>
              {s}
            </span>
          ))}
        </div>
      )}
      {views.map((v) => {
        switch (v.kind) {
          case 'array':
            return <ArrayView key={`a-${v.name}`} name={v.name} value={v.value} pointers={v.pointers} range={v.range} change={changes[v.name]} stepKey={index} />;
          case 'grid':
            return <GridView key={`g-${v.name}`} name={v.name} value={v.value} cell={v.cell} change={changes[v.name]} stepKey={index} />;
          case 'stack':
            return <StackView key={`s-${v.name}`} name={v.name} value={v.value} mode={v.mode} change={changes[v.name]} />;
          case 'map':
            return <MapView key={`m-${v.name}`} name={v.name} value={v.value} change={changes[v.name]} stepKey={index} />;
          case 'nodes':
            return <NodeGraphView key="nodes" names={v.names} locals={step.locals} />;
          case 'vars':
            return <VarsView key="vars" names={v.names} locals={step.locals} changes={changes} stepKey={index} />;
        }
      })}
      {views.length === 0 && <p className="text-sm text-muted">No local variables yet.</p>}
      {step.event === 'return' && (
        <motion.div
          key={index}
          initial={{ opacity: 0, y: 6 }}
          animate={{ opacity: 1, y: 0 }}
          className={`rounded-2xl border px-3 py-2 font-mono text-sm ${step.depth === 0 ? 'border-solved bg-solved/10' : 'border-line bg-surface'}`}
        >
          <span className="text-muted">{step.depth === 0 ? 'returns ' : `${step.fn}() returns `}</span>
          {repr(step.returnValue, 120)}
        </motion.div>
      )}
    </div>
  );
}
