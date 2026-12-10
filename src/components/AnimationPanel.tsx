import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { getEngine } from '../engine/client';
import { MAX_SECONDS, MAX_STEPS, type CaseInfo, type LoadProgress, type TraceResult } from '../engine/types';
import { useProgress } from '../hooks/useProgress';
import { progressStore } from '../lib/progress';
import { parseComplexity } from '../lib/pyHighlight';
import { LEVELS, LEVEL_LABEL as LEVEL_NAME, type LevelKey, type ProblemContent } from '../lib/types';
import { buildRun, cleanMessage, editableFrom, starterCode, userCodeStore } from '../lib/userCode';
import { CodeEditor } from './CodeEditor';
import { CompareView } from './CompareView';
import { CheckIcon, CloseIcon, CompareIcon, ExpandIcon, PanelIcon, PlayIcon } from './Icons';
import { LevelPath } from './LevelPath';
import { Player } from './Player';
import { RuntimeLoader } from './RuntimeLoader';
import { StepCompare, stepLabel } from './StepCompare';

type Traces = Partial<Record<LevelKey, TraceResult>>;
type Selection = { kind: 'case'; index: number } | { kind: 'custom'; json: string };
type Submitted = { code: string; prelude: string; nonce: number };
/** Result of the learner's code on one example. */
type CaseResult = 'pass' | 'fail' | 'error' | 'stopped' | 'pending';

function caseResult(t: TraceResult): CaseResult {
  if (t.error) return 'error';
  if (t.stopped) return 'stopped';
  return t.passed === false ? 'fail' : 'pass';
}

/** One line explaining a result that did not pass: what came back versus what was expected. */
function caseDetail(t: TraceResult, expected: unknown): string | null {
  if (t.error) return `${t.error.type}: ${cleanMessage(t.error.message)}${t.error.line ? ` (line ${t.error.line})` : ''}`;
  if (t.stopped) return `stopped after ${t.stopped === 'steps' ? `${MAX_STEPS.toLocaleString()} steps` : `${MAX_SECONDS} seconds`}: is there a loop that never ends?`;
  if (t.passed === false) return `got ${pretty(t.output)}, expected ${pretty(expected)}`;
  return null;
}

const RESULT_STYLE: Record<CaseResult, string> = {
  pass: 'border-solved/40 bg-solved/10 text-solved',
  fail: 'border-hard/40 bg-hard/10 text-hard',
  error: 'border-hard/40 bg-hard/10 text-hard',
  stopped: 'border-medium/40 bg-medium/10 text-medium',
  pending: 'border-line text-muted',
};
const RESULT_TEXT: Record<CaseResult, string> = { pass: 'passed', fail: 'wrong answer', error: 'error', stopped: 'too long', pending: 'running…' };

function compactJson(v: unknown) {
  return JSON.stringify(v);
}

/** Python-flavoured, readable value: [1, 2, 3], "abc", True, None. */
function pretty(v: unknown): string {
  if (v === null || v === undefined) return 'None';
  if (v === true) return 'True';
  if (v === false) return 'False';
  if (Array.isArray(v)) return `[${v.map(pretty).join(', ')}]`;
  if (typeof v === 'object') return `{${Object.entries(v as Record<string, unknown>).map(([k, x]) => `${JSON.stringify(k)}: ${pretty(x)}`).join(', ')}}`;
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

export function AnimationPanel({ content, wide, onToggleWide }: { content: ProblemContent; wide: boolean; onToggleWide?: () => void }) {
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

  // "Your code": the learner's own solution.
  const [mine, setMine] = useState(false);
  // Two solutions side by side on one clock.
  const [compare, setCompare] = useState(false);
  const [editing, setEditing] = useState(true);
  const [draft, setDraft] = useState<string>(() => userCodeStore.get(meta.slug) ?? '');
  const [submitted, setSubmitted] = useState<Submitted | null>(null);
  const [mineTrace, setMineTrace] = useState<TraceResult | null>(null);
  const [mineResults, setMineResults] = useState<CaseResult[]>([]);
  const [mineDetails, setMineDetails] = useState<(string | null)[]>([]);
  const [mineError, setMineError] = useState<{ message: string; line: number | null } | null>(null);
  const [mineRunning, setMineRunning] = useState(false);
  const mineRunId = useRef(0);
  const handledNonce = useRef(0);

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

  // Start the editor with a template once the parameter names are known.
  useEffect(() => {
    if (!draft && params.length) setDraft(starterCode(params));
  }, [draft, params]);

  const changeDraft = (v: string) => {
    setDraft(v);
    userCodeStore.set(meta.slug, v);
  };
  const loadDraft = (v: string) => {
    changeDraft(v);
    setMineError(null);
  };

  const runMine = () => {
    if (!params.length || mineRunning) return;
    setSubmitted({ ...buildRun(draft, code.brute, params), nonce: Date.now() });
  };

  // Trace the learner's code on the selected input; after a new Run, also check every example.
  useEffect(() => {
    if (!ready || !submitted) return;
    if (selection.kind === 'case' && cases.length === 0) return;
    const id = ++mineRunId.current;
    const fresh = handledNonce.current !== submitted.nonce;
    handledNonce.current = submitted.nonce;
    setMineRunning(true);
    setMineError(null);
    if (fresh) {
      setMineResults(cases.map((): CaseResult => 'pending'));
      setMineDetails([]);
    }
    (async () => {
      try {
        const t =
          selection.kind === 'case'
            ? await engine.trace(submitted.code, { caseIndex: selection.index, prelude: submitted.prelude })
            : await engine.trace(submitted.code, { input: selection.json, prelude: submitted.prelude });
        if (mineRunId.current !== id) return;
        if (t.steps.length === 0 && t.error) {
          // The code did not even start (syntax error, missing solve, …): stay in the editor.
          setMineError({ message: `${t.error.type}: ${cleanMessage(t.error.message)}`, line: t.error.line ?? null });
          setMineTrace(null);
          setMineResults(cases.map((): CaseResult => 'error'));
          setEditing(true);
          return;
        }
        setMineTrace(t);
        if (!fresh) return;
        setEditing(false);
        const results: CaseResult[] = [];
        const details: (string | null)[] = [];
        for (let i = 0; i < cases.length; i++) {
          const r =
            selection.kind === 'case' && selection.index === i
              ? t
              : await engine.trace(submitted.code, { caseIndex: i, prelude: submitted.prelude });
          if (mineRunId.current !== id) return;
          results.push(caseResult(r));
          details.push(caseDetail(r, cases[i].expected));
          setMineResults([...results, ...cases.slice(i + 1).map((): CaseResult => 'pending')]);
          setMineDetails([...details]);
        }
      } catch (e) {
        if (mineRunId.current !== id) return;
        setMineError({ message: e instanceof Error ? e.message : String(e), line: null });
        setMineTrace(null);
        setEditing(true);
        if (!engine.isReady) {
          setReady(false);
          start();
        }
      } finally {
        if (mineRunId.current === id) setMineRunning(false);
      }
    })();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [ready, submitted, inputKey, cases.length, engine]);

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
    `min-h-[36px] rounded-lg px-2.5 text-xs font-medium transition-colors ${active ? 'bg-surface text-ink shadow-soft' : 'text-muted hover:text-ink'}`;
  const expected = selection.kind === 'case' ? cases[selection.index]?.expected : undefined;
  const why = mine ? undefined : level === 'better' ? meta.whyFaster?.better : level === 'optimal' ? meta.whyFaster?.optimal : undefined;
  const shownTrace = mine ? mineTrace : trace;
  const shownInput: Record<string, unknown> | null = useMemo(() => {
    if (selection.kind === 'custom') {
      try {
        return JSON.parse(selection.json) as Record<string, unknown>;
      } catch {
        return null;
      }
    }
    return (cases[selection.index]?.input as Record<string, unknown> | undefined) ?? null;
  }, [selection, cases]);
  const allPass = mineResults.length > 0 && mineResults.every((r) => r === 'pass');

  const resultChips = mineResults.length > 0 && (
    <div className="flex flex-wrap items-center gap-1.5" aria-live="polite">
      {mineResults.map((r, i) => (
        <span key={i} className={`inline-flex items-center gap-1 rounded-lg border px-2 py-1 text-xs font-medium ${RESULT_STYLE[r]}`} title={`Example ${i + 1}: ${RESULT_TEXT[r]}`}>
          {r === 'pass' ? <CheckIcon size={12} /> : r === 'pending' ? null : <CloseIcon size={12} />}
          Ex {i + 1}
          <span className="sr-only">: {RESULT_TEXT[r]}</span>
        </span>
      ))}
      {allPass && <span className="text-xs font-medium text-solved">All examples pass</span>}
      {mineDetails.some(Boolean) && (
        <ul className="w-full space-y-1 pt-1">
          {mineDetails.map((d, i) =>
            d ? (
              <li key={i} className="flex gap-2 text-xs">
                <span className={`shrink-0 font-semibold ${mineResults[i] === 'stopped' ? 'text-medium' : 'text-hard'}`}>Ex {i + 1}</span>
                <span className="min-w-0 break-words font-mono text-muted">{d}</span>
              </li>
            ) : null,
          )}
        </ul>
      )}
    </div>
  );

  return (
    <div className="flex flex-col gap-3 xl:h-full xl:min-h-0">
      {/* Toolbar: level switcher, inputs, layout toggle. */}
      <div className="flex shrink-0 flex-col gap-2">
        <div className="flex flex-wrap items-center gap-2">
          <div className="min-w-[280px] flex-1">
            <LevelPath
              active={mine ? 'mine' : level}
              onSelect={(l) => {
                setLevel(l);
                setCompare(false);
                setMine(false);
              }}
              extra={
                <button
                  type="button"
                  role="tab"
                  aria-selected={mine}
                  onClick={() => {
                    setMine(true);
                    setCompare(false);
                  }}
                  className={`flex min-h-[44px] min-w-0 items-center gap-2 rounded-xl border px-2.5 py-1.5 text-left transition-colors ${
                    mine ? 'border-brand/60 bg-brand/10' : 'border-dashed border-line bg-surface/60 hover:bg-surface2'
                  }`}
                >
                  <span className={`flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-brand font-mono text-[11px] font-bold text-white ${mine ? '' : 'opacity-60'}`}>
                    {'{}'}
                  </span>
                  <span className="min-w-0">
                    <span className={`block truncate text-sm font-semibold leading-tight ${mine ? 'text-brand' : ''}`}>Your code</span>
                    <span className="block truncate font-mono text-[11px] leading-tight text-muted">
                      {mineTrace ? `${stepLabel(mineTrace)} step${mineTrace.steps.length === 1 ? '' : 's'}` : 'write & animate'}
                    </span>
                  </span>
                </button>
              }
              complexity={complexity}
              done={done}
              steps={Object.fromEntries(LEVELS.map((l) => [l, stepLabel(traces[l])]))}
            />
          </div>
          {ready && cases.length > 0 && (
            <div className="flex flex-wrap items-center gap-1 rounded-xl bg-surface2 p-1" role="tablist" aria-label="Input">
              {cases.map((_, i) => (
                <button
                  key={i}
                  type="button"
                  role="tab"
                  aria-selected={selection.kind === 'case' && selection.index === i}
                  aria-label={`Example ${i + 1}`}
                  className={tabCls(selection.kind === 'case' && selection.index === i)}
                  onClick={() => {
                    setSelection({ kind: 'case', index: i });
                    setCustomText(compactJson(cases[i].input));
                    setShowCustom(false);
                  }}
                >
                  Ex {i + 1}
                </button>
              ))}
              <button
                type="button"
                role="tab"
                aria-selected={selection.kind === 'custom' || showCustom}
                className={tabCls(selection.kind === 'custom' || showCustom)}
                onClick={() => setShowCustom((s) => !s)}
              >
                Custom
              </button>
            </div>
          )}
          {ready && cases.length > 0 && (
            <button
              type="button"
              className={`inline-flex h-11 items-center gap-1.5 rounded-xl border px-3 text-xs font-medium transition-colors ${
                compare ? 'border-brand/60 bg-brand/10 text-ink' : 'border-line text-muted hover:bg-surface2 hover:text-ink'
              }`}
              onClick={() => setCompare((c) => !c)}
              aria-pressed={compare}
              title="Run two solutions side by side on the same input"
            >
              <CompareIcon size={15} /> Compare
            </button>
          )}
          {onToggleWide && (
            <button
              type="button"
              className="hidden h-11 items-center gap-1.5 rounded-xl border border-line px-3 text-xs font-medium text-muted transition-colors hover:bg-surface2 hover:text-ink xl:inline-flex"
              onClick={onToggleWide}
              aria-pressed={wide}
              title={wide ? 'Show the question panel' : 'Hide the question panel'}
            >
              {wide ? <PanelIcon size={15} /> : <ExpandIcon size={15} />} {wide ? 'Show question' : 'Focus'}
            </button>
          )}
        </div>

        {shownInput && (
          <div className="flex flex-wrap items-center gap-x-2 gap-y-1.5 rounded-xl border border-line bg-surface2/50 px-3 py-2" aria-label="Input for this run">
            <span className="text-[11px] font-semibold uppercase tracking-wider text-muted">
              {selection.kind === 'custom' ? 'Custom input' : `Example ${selection.index + 1}`}
            </span>
            {Object.entries(shownInput).map(([name, value]) => (
              <span
                key={name}
                className="inline-flex min-w-0 max-w-full items-baseline gap-1.5 rounded-lg border border-line bg-surface px-2.5 py-1 font-mono text-[13px]"
                title={`${name} = ${pretty(value)}`}
              >
                <span className="shrink-0 text-accent">{name}</span>
                <span className="shrink-0 text-muted">=</span>
                <span className="truncate text-ink">{pretty(value)}</span>
              </span>
            ))}
            {expected !== undefined && (
              <span className="ml-auto inline-flex items-baseline gap-1.5 rounded-lg border border-solved/30 bg-solved/10 px-2.5 py-1 font-mono text-[13px]">
                <span className="font-sans text-[11px] font-semibold uppercase tracking-wider text-solved/80">Expected</span>
                <span className="text-solved">{pretty(expected)}</span>
              </span>
            )}
          </div>
        )}
        {why && (
          <p className="text-xs text-muted">
            <span className={`font-semibold ${level === 'better' ? 'text-better' : 'text-optimal'}`}>Why it is faster: </span>
            {why}
          </p>
        )}

        {ready && (showCustom || selection.kind === 'custom') && (
          <div className="rounded-xl border border-line bg-surface p-3">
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
              rows={2}
              className="w-full resize-y rounded-lg border border-line bg-bg p-2 font-mono text-sm focus:border-brand focus:outline-none"
              aria-invalid={customError ? true : undefined}
              aria-describedby={customError ? 'custom-error' : undefined}
            />
            {customError && (
              <p id="custom-error" className="mt-1 text-xs text-hard" role="alert">
                {customError}
              </p>
            )}
            <div className="mt-2 flex flex-wrap items-center gap-2">
              <button type="button" className="btn-solid min-h-[36px]" onClick={applyCustom}>
                Run all three levels
              </button>
              <span className="text-xs text-muted">Ctrl + Enter</span>
              {selection.kind === 'custom' && shownTrace && !shownTrace.error && (
                <span className="ml-auto font-mono text-xs text-muted">output {compactJson(shownTrace.output)}</span>
              )}
            </div>
          </div>
        )}

        {runError && (
          <p className="rounded-xl border border-hard/40 bg-hard/10 p-3 text-sm text-hard" role="alert">
            {runError}
          </p>
        )}
      </div>

      {!ready ? (
        <RuntimeLoader progress={loadState} onRetry={start} />
      ) : compare ? (
        <CompareView
          key={`cmp-${inputKey}-${submitted?.nonce ?? 0}`}
          resetKey={inputKey}
          sides={{
            ...Object.fromEntries(
              LEVELS.filter((l) => traces[l]).map((l) => [l, { tone: l, code: code[l], trace: traces[l] as TraceResult, notes: notes[l] }]),
            ),
            ...(mineTrace && submitted ? { mine: { tone: 'mine' as const, code: submitted.code, trace: mineTrace } } : {}),
          }}
        />
      ) : mine && (editing || !mineTrace || !submitted) ? (
        <div className="grid gap-3 lg:grid-cols-[minmax(0,1.35fr)_minmax(0,1fr)] xl:min-h-0 xl:flex-1">
          <div className="flex min-w-0 flex-col gap-2 xl:min-h-0">
            <div className="flex shrink-0 flex-wrap items-center gap-2">
              <button type="button" className="btn-solid" onClick={runMine} disabled={mineRunning || !params.length}>
                <PlayIcon size={15} /> {mineRunning ? 'Running…' : 'Run & animate'}
              </button>
              <span className="hidden text-xs text-muted 2xl:inline">Ctrl + Enter</span>
              <span className="ml-auto text-xs text-muted">Start from</span>
              {LEVELS.map((l) => (
                <button
                  key={l}
                  type="button"
                  className="rounded-lg border border-line px-2 py-1 text-xs text-muted hover:bg-surface2 hover:text-ink"
                  onClick={() => loadDraft(editableFrom(code[l]))}
                >
                  {LEVEL_NAME[l]}
                </button>
              ))}
              <button
                type="button"
                className="rounded-lg border border-line px-2 py-1 text-xs text-muted hover:bg-surface2 hover:text-ink"
                onClick={() => loadDraft(starterCode(params))}
              >
                Blank
              </button>
            </div>
            <CodeEditor value={draft} onChange={changeDraft} onRun={runMine} errorLine={mineError?.line} />
          </div>
          <aside className="flex min-w-0 flex-col gap-3 rounded-xl border border-line bg-bg/40 p-3 text-sm xl:min-h-0 xl:overflow-y-auto" aria-label="Run results">
            {mineError && (
              <div className="rounded-lg border border-hard/40 bg-hard/10 p-3" role="alert">
                <p className="font-semibold text-hard">{mineError.line ? `Error on line ${mineError.line}` : 'Could not run your code'}</p>
                <p className="mt-1 break-words font-mono text-xs text-hard">{mineError.message}</p>
              </div>
            )}
            {resultChips}
            {mineTrace && submitted && (
              <button type="button" className="btn-ghost self-start" onClick={() => setEditing(false)}>
                <PlayIcon size={15} /> Back to the animation
              </button>
            )}
            <div className="space-y-2 text-muted">
              <p className="font-semibold text-ink">How it works</p>
              <ul className="list-disc space-y-1.5 pl-4 text-xs leading-relaxed">
                <li>
                  Write <code className="rounded bg-surface2 px-1 font-mono text-ink">solve({params.join(', ')})</code> in Python, or paste a LeetCode{' '}
                  <code className="rounded bg-surface2 px-1 font-mono text-ink">class Solution</code>. Both work.
                </li>
                <li>Run checks your code against every example and animates the one selected above, line by line.</li>
                <li>
                  <code className="font-mono text-ink">List</code>, <code className="font-mono text-ink">Optional</code>,{' '}
                  <code className="font-mono text-ink">defaultdict</code>, <code className="font-mono text-ink">deque</code>,{' '}
                  <code className="font-mono text-ink">heapq</code> and this problem's helper classes are ready to use without importing.
                </li>
                <li>Keep inputs small: a run stops after 2,000 steps or 3 seconds so the animation stays watchable.</li>
                <li>Your code is saved in this browser. "Start from" replaces it.</li>
              </ul>
            </div>
          </aside>
        </div>
      ) : mine && mineTrace && submitted ? (
        <>
          <div className="flex shrink-0 flex-wrap items-center gap-2">
            <button type="button" className="btn-ghost min-h-[36px]" onClick={() => setEditing(true)}>
              Edit code
            </button>
            {resultChips}
          </div>
          <Player
            key={`mine-${submitted.nonce}-${inputKey}`}
            code={submitted.code}
            level="mine"
            trace={mineTrace}
            traceKey={`mine-${submitted.nonce}-${inputKey}`}
            wide={wide}
            footer={<StepCompare traces={traces} active="mine" mine={mineTrace} />}
          />
        </>
      ) : trace ? (
        <Player
          key={`${level}-${inputKey}`}
          code={code[level]}
          level={level}
          trace={trace}
          traceKey={`${level}-${inputKey}`}
          notes={notes[level]}
          wide={wide}
          onComplete={onComplete}
          footer={<StepCompare traces={traces} active={level} mine={mineTrace ?? undefined} />}
        />
      ) : (
        !runError && (
          <div className="rounded-xl border border-line bg-surface p-4 text-sm text-muted" role="status">
            Tracing the {level} solution…
          </div>
        )
      )}
    </div>
  );
}
