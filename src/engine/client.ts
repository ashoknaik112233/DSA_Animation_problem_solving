/**
 * Main-thread side of the Python engine: one shared worker, lazily created
 * the first time a problem page needs it. Includes a watchdog that kills the
 * worker if a request hangs (the tracer itself stops after 3 s).
 */
import { PYODIDE_BASE } from './config';
import type { InspectResult, LoadProgress, TraceResult, WorkerRequest, WorkerResponse } from './types';

type Pending = { resolve: (json: string) => void; reject: (e: Error) => void; timer?: ReturnType<typeof setTimeout>; watchdogMs: number };
type Listener = (p: LoadProgress) => void;

const WATCHDOG_MS = 9000;
type WithoutId<T> = T extends unknown ? Omit<T, 'id'> : never;

class PyEngine {
  private worker: Worker | null = null;
  private ready: Promise<void> | null = null;
  private nextId = 1;
  private pending = new Map<number, Pending>();
  private listeners = new Set<Listener>();
  progress: LoadProgress = { phase: 'download', loaded: 0, total: 1, message: 'Waiting' };
  isReady = false;

  onProgress(fn: Listener) {
    this.listeners.add(fn);
    fn(this.progress);
    return () => {
      this.listeners.delete(fn);
    };
  }

  private emit(p: LoadProgress) {
    this.progress = p;
    this.listeners.forEach((l) => l(p));
  }

  private spawn() {
    const worker = new Worker(new URL('./pyWorker.ts', import.meta.url), { type: 'module', name: 'codeflow-python' });
    worker.onmessage = (e: MessageEvent<WorkerResponse>) => {
      const msg = e.data;
      if (msg.type === 'progress') {
        this.emit(msg.progress);
        return;
      }
      const p = this.pending.get(msg.id);
      if (!p) return;
      if (msg.type === 'start') {
        p.timer = setTimeout(() => this.kill('The code ran for too long and was stopped.'), p.watchdogMs);
        return;
      }
      if (p.timer) clearTimeout(p.timer);
      this.pending.delete(msg.id);
      if (msg.type === 'done') p.resolve(msg.json);
      else p.reject(new Error(msg.message));
    };
    worker.onerror = (e) => {
      this.emit({ phase: 'error', loaded: 0, total: 1, message: e.message || 'The Python worker crashed' });
      this.kill(e.message || 'The Python worker crashed');
    };
    this.worker = worker;
  }

  private kill(reason: string) {
    this.worker?.terminate();
    this.worker = null;
    this.ready = null;
    this.isReady = false;
    for (const p of this.pending.values()) {
      if (p.timer) clearTimeout(p.timer);
      p.reject(new Error(reason));
    }
    this.pending.clear();
  }

  private send(req: WithoutId<WorkerRequest>, watchdogMs = WATCHDOG_MS): Promise<string> {
    if (!this.worker) this.spawn();
    const id = this.nextId++;
    return new Promise<string>((resolve, reject) => {
      this.pending.set(id, { resolve, reject, watchdogMs });
      const message: WorkerRequest = { ...req, id };
      this.worker!.postMessage(message);
    });
  }

  /** Load Pyodide (once). Safe to call many times. */
  init(): Promise<void> {
    if (!this.ready) {
      this.ready = this.send({ type: 'init', base: PYODIDE_BASE }).then(() => {
        this.isReady = true;
      });
      this.ready.catch((e: unknown) => {
        this.ready = null;
        this.emit({ phase: 'error', loaded: 0, total: 1, message: e instanceof Error ? e.message : String(e) });
      });
    }
    return this.ready;
  }

  async trace(code: string, opts: { input?: string | null; caseIndex?: number; prelude?: string | null } = {}): Promise<TraceResult> {
    await this.init();
    const json = await this.send({ type: 'trace', code, input: opts.input ?? null, caseIndex: opts.caseIndex ?? 0, prelude: opts.prelude ?? null });
    const data: unknown = JSON.parse(json);
    return data as TraceResult;
  }

  async inspect(code: string): Promise<InspectResult> {
    await this.init();
    const json = await this.send({ type: 'inspect', code });
    const data: unknown = JSON.parse(json);
    return data as InspectResult;
  }
}

let engine: PyEngine | null = null;
export function getEngine(): PyEngine {
  if (!engine) engine = new PyEngine();
  return engine;
}
export type { PyEngine };
