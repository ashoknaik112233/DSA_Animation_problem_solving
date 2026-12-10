import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { getEngine } from '../engine/client';
import type { CaseInfo, LoadProgress, TraceResult } from '../engine/types';
import { useProgress } from '../hooks/useProgress';
import { progressStore } from '../lib/progress';
import { parseComplexity } from '../lib/pyHighlight';
import { LEVELS, type LevelKey, type ProblemContent } from '../lib/types';
import { LevelPath } from './LevelPath';
import { Player } from './Player';
import { RuntimeLoader } from './RuntimeLoader';
import { StepCompare, stepLabel } from './StepCompare';

type Traces = Partial<Record<LevelKey, TraceResult>>;
type Selection = { kind: 'case'; index: number } | { kind: 'custom'; json: string };

function compactJson(v: unknown) {
  return JSON.stringify(v);
}

/** Validate a custom input against the solve() parameters. Returns an error message or null. */
export function validateInput(text: string, params: string[]): { error: string | null; value?: Record<string, unknown> } {
  if (text.length > 20000) return { error: 'Input is too large to animate (keep it under 20,000 characters).' };
  let parsed: unknown;
  try {
    parsed = JSON.parse(text);
  } catch (e) {
    return { error: `Not valid JSON: ${e instanceof Error ? e.message : String(e)}` };
  }
  if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) return { error: 'Input must be a JSON object, e.g. {"nums": [1, 2, 3]}.' };
  const keys = Object.keys(parsed);
  const missing = params.filter((p) => !keys.includes(p));
  const extra = keys.filter((k) => !params.includes(k));
  if (missing.length) return { error: `Missing argument${missing.length > 1 ? 's' : ''}: ${missing.join(', ')}.` };
  if (extra.length) return { error: `Unknown argument${extra.length > 1 ? 's' : ''}: ${extra.join(', ')}. Expected ${params.join(', ')}.` };
  return { error: null, value: parsed as Record<string, unknown> };
}

export function AnimationPanel({ content, wide }: { content: ProblemContent; wide: boolean }) {
  const { meta, code, notes } = content;
  const engine = getEngine();
  const progress = useProgress();
  const done = progress[meta.slug]?.levels ?? {};
  const [loadState, setLoadState] = useState<LoadProgress>(engine.progress);
  const [ready, setReady] = useState(engine.isReady);
  const [level, setLevel] = useState<LevelKey>('brute');
  const [cases, setCases] = useState<CaseInfo[]>([]);
  const [params, setParams] = useState<string[]>([]);
  const [selection, setSelection] = useState<Selection>({ kind: 'case', index: 0 });
  const [traces, setTraces] = useState<Traces>({});
  const [runError, setRunError] = useState<string | null>(null);
  const [customText, setCustomText] = useState('');
  const [customError, setCustomError] = useState<string | null>(null);
  const [showCustom, setShowCustom] = useState(false);
  const runId = useRef(0);

  const complexity = useMemo(
    () => Object.fromEntries(LEVELS.map((l) => [l, parseComplexity(code[l])])) as Record<LevelKey, { time?: string; space?: string }>,
    [code],
  );

  const start = useCallback(() => {
    engine
      .init()
      .then(() => setReady(true))
      .catch(() => setReady(false));
  }, [engine]);

  useEffect(() => engine.onProgress(setLoadState), [engine]);
  useEffect(() => start(), [start]);

  // Read the default cases and parameter names from the brute-force file.
  useEffect(() => {
    if (!ready) return;
    let alive = true;
    engine
      .inspect(code.brute)
      .then((info) => {
        if (!alive) return;
        if (info.error) setRunError(info.error);
        setCases(info.cases);
        setParams(info.params);
        setCustomText(info.cases[0] ? compactJson(info.cases[0].input) : '{}');
      })
      .catch((e: unknown) => alive && setRunError(e instanceof Error ? e.message : String(e)));
    return () => {
      alive = false;
    };
  }, [ready, engine, code.brute]);

  const inputKey = selection.kind === 'case' ? `case-${selection.index}` : `custom-${selection.json}`;

  // Trace all three levels on the selected input; the visible level first.
  useEffect(() => {
    if (!ready || (selection.kind === 'case' && cases.length === 0)) return;
    const id = ++runId.current;
    setTraces({});
    setRunError(null);
    const order = [level, ...LEVELS.filter((l) => l !== level)];
    (async () => {
      for (const l of order) {
        try {
          const t =
            selection.kind === 'case'
              ? await engine.trace(code[l], { caseIndex: selection.index })
              : await engine.trace(code[l], { input: selection.json });
          if (runId.current !== id) return;
          setTraces((prev) => ({ ...prev, [l]: t }));
        } catch (e) {
          if (runId.current !== id) return;
          setRunError(e instanceof Error ? e.message : String(e));
          if (!engine.isReady) {
            setReady(false);
            start();
          }
          return;
        }
      }
    })();
    // `level` is intentionally not a dependency: switching level reuses the traces.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [ready, inputKey, cases.length, code, engine]);

  const trace = traces[level];
  const onComplete = useCallback(() => progressStore.completeLevel(meta.slug, level), [meta.slug, level]);

  const applyCustom = () => {
    const { error, value } = validateInput(customText, params);
    setCustomError(error);
    if (!error && value) setSelection({ kind: 'custom', json: JSON.stringify(value) });
  };

  const tabCls = (active: boolean) =>
    `min-h-[44px] rounded-xl px-3 text-sm font-medium transition-colors ${active ? 'bg-surface shadow-soft text-ink' : 'text-muted hover:text-ink'}`;
  const expected = selection.kind === 'case' ? cases[selection.index]?.expected : undefined;

  return (
    <div className="flex flex-col gap-4">
      <LevelPath
        active={level}
        onSelect={setLevel}
        complexity={complexity}
        done={done}
        steps={Object.fromEntries(LEVELS.map((l) => [l, stepLabel(traces[l])]))}
        why={meta.whyFaster}
      />

      {!ready ? (
        <RuntimeLoader progress={loadState} onRetry={start} />
      ) : (
        <>
          <div className="flex flex-col gap-2">
            <div className="flex flex-wrap items-center gap-1 rounded-2xl bg-surface2 p-1" role="tablist" aria-label="Input">
              {cases.map((_, i) => (
                <button
                  key={i}
                  type="button"
                  role="tab"
                  aria-selected={selection.kind === 'case' && selection.index === i}
                  className={tabCls(selection.kind === 'case' && selection.index === i)}
                  onClick={() => {
                    setSelection({ kind: 'case', index: i });
                    setCustomText(compactJson(cases[i].input));
                    setShowCustom(false);
                  }}
                >
                  Example {i + 1}
                </button>
              ))}
              <button
                type="button"
                role="tab"
                aria-selected={selection.kind === 'custom' || showCustom}
                className={tabCls(selection.kind === 'custom' || showCustom)}
                onClick={() => setShowCustom((s) => !s)}
              >
                Custom input
              </button>
            </div>
            {selection.kind === 'case' && cases[selection.index] && (
              <p className="break-all font-mono text-xs text-muted">
                input {compactJson(cases[selection.index].input)}
                {expected !== undefined && <> · expected {compactJson(expected)}</>}
              </p>
            )}
            {(showCustom || selection.kind === 'custom') && (
              <div className="rounded-2xl border border-line bg-surface p-3">
                <label htmlFor="custom-input" className="mb-1 block text-xs font-medium text-muted">
                  Arguments as JSON ({params.join(', ')}). Keep it small so the animation stays readable.
                </label>
                <textarea
                  id="custom-input"
                  value={customText}
                  onChange={(e) => {
                    setCustomText(e.target.value);
                    setCustomError(null);
                  }}
                  onKeyDown={(e) => {
                    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) applyCustom();
                  }}
                  spellCheck={false}
                  rows={3}
                  className="w-full resize-y rounded-xl border border-line bg-bg p-2 font-mono text-sm focus:border-brand focus:outline-none"
                  aria-invalid={customError ? true : undefined}
                  aria-describedby={customError ? 'custom-error' : undefined}
                />
                {customError && (
                  <p id="custom-error" className="mt-1 text-xs text-hard" role="alert">
                    {customError}
                  </p>
                )}
                <div className="mt-2 flex flex-wrap items-center gap-2">
                  <button type="button" className="btn-solid" onClick={applyCustom}>
                    Run all three levels
                  </button>
                  <span className="text-xs text-muted">Ctrl + Enter</span>
                </div>
              </div>
            )}
          </div>

          {runError && (
            <p className="rounded-2xl border border-hard/40 bg-hard/10 p-3 text-sm text-hard" role="alert">
              {runError}
            </p>
          )}

          {trace ? (
            <Player
              key={`${level}-${inputKey}`}
              code={code[level]}
              level={level}
              trace={trace}
              traceKey={`${level}-${inputKey}`}
              notes={notes[level]}
              wide={wide}
              onComplete={onComplete}
            />
          ) : (
            !runError && (
              <div className="rounded-2xl border border-line bg-surface p-4 text-sm text-muted" role="status">
                Tracing the {level} solution…
              </div>
            )
          )}

          {selection.kind === 'custom' && trace && !trace.error && (
            <p className="font-mono text-xs text-muted">output {compactJson(trace.output)}</p>
          )}

          <StepCompare traces={traces} active={level} />
        </>
      )}
    </div>
  );
}
