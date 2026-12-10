/// <reference lib="webworker" />
/**
 * Runs Python in a background thread. Loads Pyodide once, installs tracer.py
 * as a module, then answers 'trace' and 'inspect' requests one at a time.
 */
import type { loadPyodide as LoadPyodide, PyodideAPI } from 'pyodide';
import { PYODIDE_EXPECTED_BYTES } from './config';
import tracerSource from './tracer.py?raw';
import type { LoadProgress, WorkerRequest, WorkerResponse } from './types';

declare const self: DedicatedWorkerGlobalScope;

interface TracerModule {
  trace_json(code: string, input: string | null, caseIndex: number, prelude: string | null): string;
  inspect_json(code: string): string;
}

let tracer: TracerModule | null = null;
let loading: Promise<TracerModule> | null = null;

function post(msg: WorkerResponse) {
  self.postMessage(msg);
}

function progress(p: LoadProgress) {
  post({ type: 'progress', progress: p });
}

/** Wrap fetch so we can report real download progress of the runtime files. */
function trackDownloads() {
  const original = self.fetch.bind(self);
  const sizes = new Map<string, number>();
  const loaded = new Map<string, number>();
  const report = () => {
    const known = [...sizes.values()].reduce((a, b) => a + b, 0);
    const total = Math.max(PYODIDE_EXPECTED_BYTES, known);
    const done = [...loaded.values()].reduce((a, b) => a + b, 0);
    progress({ phase: 'download', loaded: Math.min(done, total), total, message: 'Downloading the Python runtime' });
  };
  self.fetch = async (input: RequestInfo | URL, init?: RequestInit) => {
    const res = await original(input, init);
    const url = typeof input === 'string' ? input : input instanceof URL ? input.href : input.url;
    if (!res.body || !res.ok) return res;
    const length = Number(res.headers.get('content-length')) || 0;
    if (length) sizes.set(url, length);
    loaded.set(url, 0);
    const reader = res.body.getReader();
    const stream = new ReadableStream<Uint8Array>({
      async pull(controller) {
        const { done, value } = await reader.read();
        if (done) {
          controller.close();
          return;
        }
        loaded.set(url, (loaded.get(url) ?? 0) + value.byteLength);
        report();
        controller.enqueue(value);
      },
      cancel(reason) {
        return reader.cancel(reason);
      },
    });
    return new Response(stream, { status: res.status, statusText: res.statusText, headers: res.headers });
  };
  return () => {
    self.fetch = original;
  };
}

async function init(baseSetting: string): Promise<TracerModule> {
  if (tracer) return tracer;
  // Allow a relative base (resolved against this worker script) as well as a full URL.
  const base = new URL(baseSetting, self.location.href).href;
  if (!loading) {
    loading = (async () => {
      progress({ phase: 'download', loaded: 0, total: PYODIDE_EXPECTED_BYTES, message: 'Downloading the Python runtime' });
      const restore = trackDownloads();
      let py: PyodideAPI;
      try {
        const mod = (await import(/* @vite-ignore */ `${base}pyodide.mjs`)) as { loadPyodide: typeof LoadPyodide };
        py = await mod.loadPyodide({ indexURL: base });
      } finally {
        restore();
      }
      progress({ phase: 'tracer', loaded: 1, total: 1, message: 'Preparing the tracer' });
      py.FS.writeFile('/home/pyodide/codeflow_tracer.py', tracerSource);
      py.runPython('import sys\nif "/home/pyodide" not in sys.path: sys.path.insert(0, "/home/pyodide")\nsys.setrecursionlimit(600)');
      tracer = py.pyimport('codeflow_tracer') as TracerModule;
      progress({ phase: 'ready', loaded: 1, total: 1, message: 'Ready' });
      return tracer;
    })();
    loading.catch(() => {
      loading = null;
    });
  }
  return loading;
}

self.onmessage = async (event: MessageEvent<WorkerRequest>) => {
  const req = event.data;
  try {
    if (req.type === 'init') {
      await init(req.base);
      post({ type: 'done', id: req.id, json: '{}' });
      return;
    }
    if (!tracer) throw new Error('Python is not loaded yet');
    post({ type: 'start', id: req.id });
    const json = req.type === 'trace' ? tracer.trace_json(req.code, req.input, req.caseIndex, req.prelude ?? null) : tracer.inspect_json(req.code);
    post({ type: 'done', id: req.id, json });
  } catch (e) {
    const message = e instanceof Error ? e.message : String(e);
    if (req.type === 'init') progress({ phase: 'error', loaded: 0, total: 1, message });
    post({ type: 'error', id: req.id, message });
  }
};
