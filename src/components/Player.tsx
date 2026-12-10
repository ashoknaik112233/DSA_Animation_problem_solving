import { motion } from 'framer-motion';
import { useMemo } from 'react';
import { explainStep } from '../engine/explain';
import { analyseTrace } from '../engine/layout';
import type { TraceResult } from '../engine/types';
import { MAX_SECONDS, MAX_STEPS } from '../engine/types';
import { usePlayer } from '../hooks/usePlayer';
import { LEVEL_LABEL, type LevelKey } from '../lib/types';

/** A built-in level, or the learner's own code. */
export type Tone = LevelKey | 'mine';
import { StepView } from '../visualizers/StepView';
import { CodePanel } from './CodePanel';
import { PlayerControls } from './PlayerControls';

export const LEVEL_RGB: Record<Tone, string> = {
  brute: 'rgb(var(--brute))',
  better: 'rgb(var(--better))',
  optimal: 'rgb(var(--optimal))',
  mine: 'rgb(var(--brand))',
};
const LEVEL_TEXT: Record<Tone, string> = { brute: 'text-brute', better: 'text-better', optimal: 'text-optimal', mine: 'text-brand' };
const LEVEL_BORDER: Record<Tone, string> = { brute: 'border-brute/50', better: 'border-better/50', optimal: 'border-optimal/50', mine: 'border-brand/50' };
const TONE_LABEL: Record<Tone, string> = { ...LEVEL_LABEL, mine: 'Your code' };

interface Props {
  code: string;
  level: Tone;
  trace: TraceResult;
  traceKey: string;
  notes?: Record<string, string>;
  autoplay?: boolean;
  wide?: boolean;
  onComplete?: () => void;
  /** Extra content shown under the drawing, e.g. the step comparison. */
  footer?: React.ReactNode;
}

/** How many times each line has run up to (and including) step `index`. */
export function lineHits(steps: TraceResult['steps'], index: number) {
  const m = new Map<number, number>();
  for (let i = 0; i <= index && i < steps.length; i++) {
    const s = steps[i];
    if (s.event === 'call' || (s.event === 'return' && i > 0 && steps[i - 1].event === 'line' && steps[i - 1].line === s.line && steps[i - 1].frame === s.frame)) continue;
    m.set(s.line, (m.get(s.line) ?? 0) + 1);
  }
  return m;
}

export function Player({ code, level, trace, traceKey, notes, autoplay = true, wide = false, onComplete, footer }: Props) {
  const steps = trace.steps;
  const lines = useMemo(() => code.split('\n'), [code]);
  const analysis = useMemo(() => analyseTrace(code, steps, trace.params ?? []), [code, steps, trace.params]);
  const player = usePlayer(steps.length, traceKey, { autoplay, onEnd: trace.error || trace.stopped ? undefined : onComplete });
  const { index } = player;
  const step = steps[index];

  const hits = useMemo(() => lineHits(steps, index), [steps, index]);

  const explanation = useMemo(() => explainStep(steps, index, lines, notes), [steps, index, lines, notes]);
  const lineText = step ? (lines[step.line - 1] ?? '').trim() : '';
  const atEnd = index === steps.length - 1;

  return (
    <div className="flex flex-col gap-3 xl:min-h-0 xl:flex-1">
      <PlayerControls
        index={index}
        total={steps.length}
        playing={player.playing}
        speed={player.speed}
        onToggle={player.toggle}
        onNext={player.next}
        onPrev={player.prev}
        onReset={player.reset}
        onSeek={player.seek}
        onSpeed={player.setSpeed}
        accent={LEVEL_RGB[level]}
      />

      <div className={`grid gap-3 xl:min-h-0 xl:flex-1 ${wide ? 'lg:grid-cols-[minmax(0,1fr)_minmax(0,1.15fr)]' : 'lg:grid-cols-2'}`}>
      <div className="flex min-w-0 flex-col gap-3 xl:min-h-0">
      <div className={`shrink-0 rounded-xl border bg-surface p-3 ${LEVEL_BORDER[level]}`} aria-live="polite" aria-atomic="true">
        {step ? (
          <>
            <div className="flex flex-wrap items-center gap-2 text-xs">
              <span className={`rounded-md bg-surface2 px-1.5 py-0.5 font-mono font-semibold ${LEVEL_TEXT[level]}`}>
                {step.event === 'return' ? 'return' : step.event === 'call' ? 'call' : `line ${step.line}`}
              </span>
              <code className="truncate font-mono text-muted">{lineText}</code>
            </div>
            <motion.div key={index} initial={{ opacity: 0.4, y: 3 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.15 }}>
                {explanation.note && <p className="mt-2 text-sm font-medium">{explanation.note}</p>}
                <p className={`mt-1 text-sm ${explanation.note ? 'text-muted' : 'font-medium'}`}>{explanation.title}</p>
                {explanation.details.length > 0 && explanation.details.join(', ') !== explanation.title && (
                  <div className="mt-2 flex flex-wrap gap-1.5">
                    {explanation.details.map((d, i) => (
                      <span key={i} className="rounded-lg bg-surface2 px-2 py-0.5 font-mono text-xs">
                        {d}
                      </span>
                    ))}
                  </div>
                )}
            </motion.div>
          </>
        ) : (
          <p className="text-sm text-muted">No lines ran.</p>
        )}
        {atEnd && trace.error && (
          <p className="mt-2 rounded-xl bg-hard/10 p-2 font-mono text-xs text-hard">
            {trace.error.type}: {trace.error.message}
            {trace.error.line ? ` (line ${trace.error.line})` : ''}
          </p>
        )}
        {atEnd && trace.stopped && (
          <p className="mt-2 rounded-xl bg-medium/10 p-2 text-xs text-medium">
            {trace.stopped === 'steps'
              ? `Stopped after ${MAX_STEPS.toLocaleString()} steps so the animation stays watchable. Try a smaller input.`
              : `Stopped after ${MAX_SECONDS} seconds. The input is too large to animate – try a smaller one.`}
          </p>
        )}
        {atEnd && !trace.error && !trace.stopped && trace.passed !== null && (
          <p className={`mt-2 text-xs font-medium ${trace.passed ? 'text-solved' : 'text-hard'}`}>
            {trace.passed ? `✓ ${TONE_LABEL[level]} returned the expected answer.` : '✗ This output differs from the expected answer.'}
          </p>
        )}
      </div>

        <CodePanel fill code={code} level={level} line={step?.line ?? null} hits={hits} errorLine={atEnd ? trace.error?.line : null} notes={notes} />
      </div>

      <div className="flex min-w-0 flex-col gap-3 rounded-xl border border-line bg-bg/40 p-3 xl:min-h-0 xl:overflow-y-auto" aria-label="Variables">
        <div className="min-w-0 flex-1">
          <StepView steps={steps} index={index} analysis={analysis} />
        </div>
        {footer}
      </div>
      </div>
    </div>
  );
}
