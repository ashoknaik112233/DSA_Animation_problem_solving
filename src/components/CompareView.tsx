import { useMemo, useState } from 'react';
import { explainStep } from '../engine/explain';
import { analyseTrace } from '../engine/layout';
import type { TraceResult } from '../engine/types';
import { usePlayer } from '../hooks/usePlayer';
import { LEVEL_LABEL } from '../lib/types';
import { StepView } from '../visualizers/StepView';
import { CodePanel } from './CodePanel';
import { CheckIcon } from './Icons';
import { lineHits, type Tone } from './Player';
import { PlayerControls } from './PlayerControls';

export interface CompareSide {
  tone: Tone;
  code: string;
  trace: TraceResult;
  notes?: Record<string, string>;
}

const LABEL: Record<Tone, string> = { ...LEVEL_LABEL, mine: 'Your code' };
const TEXT: Record<Tone, string> = { brute: 'text-brute', better: 'text-better', optimal: 'text-optimal', mine: 'text-brand' };
const BAR: Record<Tone, string> = { brute: 'bg-brute', better: 'bg-better', optimal: 'bg-optimal', mine: 'bg-brand' };

/** One side of the comparison, showing its own step at the shared clock. */
function Pane({ side, clock, onPick, options }: { side: CompareSide; clock: number; onPick: (t: Tone) => void; options: Tone[] }) {
  const { code, trace, tone, notes } = side;
  const steps = trace.steps;
  const total = steps.length;
  const index = Math.min(clock, Math.max(0, total - 1));
  const finished = total > 0 && clock >= total - 1;
  const lines = useMemo(() => code.split('\n'), [code]);
  const analysis = useMemo(() => analyseTrace(code, steps, trace.params ?? []), [code, steps, trace.params]);
  const hits = useMemo(() => lineHits(steps, index), [steps, index]);
  const explanation = useMemo(() => explainStep(steps, index, lines, notes), [steps, index, lines, notes]);
  const step = steps[index];

  return (
    <div className="flex min-w-0 flex-col gap-2 xl:min-h-0">
      <div className="flex shrink-0 items-center gap-2">
        <select
          value={tone}
          onChange={(e) => onPick(e.target.value as Tone)}
          className={`h-9 rounded-lg border border-line bg-surface px-2 text-sm font-semibold ${TEXT[tone]}`}
          aria-label="Solution to show on this side"
        >
          {options.map((o) => (
            <option key={o} value={o}>
              {LABEL[o]}
            </option>
          ))}
        </select>
        <div className="h-1.5 min-w-[60px] flex-1 overflow-hidden rounded-full bg-surface2">
          <div className={`h-full rounded-full ${BAR[tone]} transition-[width] duration-200`} style={{ width: `${total ? ((index + 1) / total) * 100 : 0}%` }} />
        </div>
        <span className="shrink-0 font-mono text-xs text-muted">
          <span className="font-semibold text-ink">{index + 1}</span>/{total}
        </span>
        {finished && (
          <span className="inline-flex shrink-0 items-center gap-1 rounded-md border border-solved/40 bg-solved/10 px-1.5 py-0.5 text-[11px] font-medium text-solved">
            <CheckIcon size={11} /> done
          </span>
        )}
      </div>

      <p className="shrink-0 truncate rounded-lg border border-line bg-surface px-3 py-2 text-sm" title={explanation.title}>
        <span className={`mr-2 font-mono text-xs ${TEXT[tone]}`}>{step ? (step.event === 'return' ? 'return' : `line ${step.line}`) : '–'}</span>
        {explanation.note ?? explanation.title}
      </p>

      <div className="grid gap-2 xl:min-h-0 xl:flex-1 xl:grid-rows-[minmax(0,1.1fr)_minmax(0,1fr)]">
        <CodePanel fill code={code} level={tone} line={step?.line ?? null} hits={hits} errorLine={finished ? trace.error?.line : null} notes={notes} />
        <div className="min-w-0 rounded-xl border border-line bg-bg/40 p-2 xl:min-h-0 xl:overflow-y-auto">
          <StepView steps={steps} index={index} analysis={analysis} />
        </div>
      </div>
    </div>
  );
}

/**
 * Two solutions on the same input, driven by one clock: each tick advances
 * both by one executed line, so the faster one visibly finishes first.
 */
export function CompareView({ sides, resetKey }: { sides: Partial<Record<Tone, CompareSide>>; resetKey: string }) {
  const options = (['brute', 'better', 'optimal', 'mine'] as Tone[]).filter((t) => sides[t]);
  const [left, setLeft] = useState<Tone>(options.includes('brute') ? 'brute' : options[0]);
  const [right, setRight] = useState<Tone>(options.includes('mine') ? 'mine' : options.includes('optimal') ? 'optimal' : options[options.length - 1]);
  const a = sides[left];
  const b = sides[right];
  const longest = Math.max(a?.trace.steps.length ?? 0, b?.trace.steps.length ?? 0);
  const player = usePlayer(longest, `${resetKey}-${left}-${right}`, { autoplay: true });

  if (!a || !b) return <p className="text-sm text-muted">Tracing the solutions…</p>;
  const ratio = a.trace.steps.length && b.trace.steps.length ? a.trace.steps.length / b.trace.steps.length : null;

  return (
    <div className="flex flex-col gap-3 xl:min-h-0 xl:flex-1">
      <PlayerControls
        index={player.index}
        total={longest}
        playing={player.playing}
        speed={player.speed}
        onToggle={player.toggle}
        onNext={player.next}
        onPrev={player.prev}
        onReset={player.reset}
        onSeek={player.seek}
        onSpeed={player.setSpeed}
        accent="rgb(var(--brand))"
      />
      {ratio !== null && ratio !== 1 && (
        <p className="shrink-0 text-xs text-muted">
          On this input <span className={`font-semibold ${TEXT[ratio > 1 ? right : left]}`}>{LABEL[ratio > 1 ? right : left]}</span> runs{' '}
          <span className="font-semibold text-ink">{(ratio > 1 ? ratio : 1 / ratio).toFixed(1)}×</span> fewer lines than{' '}
          <span className={`font-semibold ${TEXT[ratio > 1 ? left : right]}`}>{LABEL[ratio > 1 ? left : right]}</span>. Both advance one line per tick.
        </p>
      )}
      <div className="grid gap-4 lg:grid-cols-2 xl:min-h-0 xl:flex-1">
        <Pane side={a} clock={player.index} onPick={setLeft} options={options} />
        <Pane side={b} clock={player.index} onPick={setRight} options={options} />
      </div>
    </div>
  );
}

