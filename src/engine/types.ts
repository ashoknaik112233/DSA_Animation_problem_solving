/** A JSON snapshot of one Python value, produced by tracer.py. */
export type PyValue =
  | { k: 'none' }
  | { k: 'bool'; v: boolean }
  | { k: 'int'; v: number | string }
  | { k: 'float'; v: number | string }
  | { k: 'str'; v: string; more?: number }
  | { k: 'list'; py: 'list' | 'tuple' | 'deque'; items: PyValue[]; more?: number }
  | { k: 'set'; py: string; items: PyValue[]; more?: number }
  | { k: 'dict'; py: string; entries: [PyValue, PyValue][]; more?: number }
  | { k: 'obj'; py: string; id: number; fields: Record<string, PyValue> }
  | { k: 'ref'; py: string; id: number }
  | { k: 'other'; py: string; repr: string };

export type Locals = Record<string, PyValue>;

export interface Step {
  /** Line that just ran (1-based). */
  line: number;
  /** 'line': the line finished. 'call': the line is calling a function. 'return': the function returns. */
  event: 'line' | 'call' | 'return';
  depth: number;
  frame: number;
  fn: string;
  stack: string[];
  /** Locals of the frame after the line ran. */
  locals: Locals;
  /** Only on the first step of each call: the arguments, before any line ran. */
  before?: Locals;
  returnValue?: PyValue;
}

export interface TraceError {
  type: string;
  message: string;
  line: number | null;
}

export type JsonValue = null | boolean | number | string | JsonValue[] | { [key: string]: JsonValue };

export interface TraceResult {
  steps: Step[];
  stopped: 'steps' | 'time' | null;
  error: TraceError | null;
  output: JsonValue;
  passed: boolean | null;
  params?: string[];
  durationMs?: number;
}

export interface CaseInfo {
  input: Record<string, JsonValue>;
  expected: JsonValue;
}

export interface InspectResult {
  params: string[];
  cases: CaseInfo[];
  error?: string;
}

export interface LoadProgress {
  phase: 'download' | 'start' | 'tracer' | 'ready' | 'error';
  loaded: number;
  total: number;
  message: string;
}

// ---- worker protocol ----
export type WorkerRequest =
  | { type: 'init'; id: number; base: string }
  | { type: 'trace'; id: number; code: string; input: string | null; caseIndex: number; prelude?: string | null }
  | { type: 'inspect'; id: number; code: string };

export type WorkerResponse =
  | { type: 'progress'; progress: LoadProgress }
  | { type: 'start'; id: number }
  | { type: 'done'; id: number; json: string }
  | { type: 'error'; id: number; message: string };

export const MAX_STEPS = 2000;
export const MAX_SECONDS = 3;
