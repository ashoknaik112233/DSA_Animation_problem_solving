/**
 * Back up and restore everything VizoraX keeps in this browser: progress,
 * bookmarks, the learner's own code, the chosen roadmap station and theme.
 * There are no accounts, so a backup file is how progress moves to another
 * browser or survives clearing site data.
 */
import { progressStore } from './progress';

const PREFIX = 'codeflow:';
const APP = 'vizorax';
/** Backups made under the project's earlier names. */
const OLD_APPS = ['code-flow', 'mindora'];
const VERSION = 1;
/** Refuse anything larger: a real backup is a few kilobytes. */
const MAX_BYTES = 5_000_000;

interface BackupFile {
  app: string;
  version: number;
  exportedAt: string;
  data: Record<string, string>;
}

function collect(): Record<string, string> {
  const data: Record<string, string> = {};
  for (let i = 0; i < localStorage.length; i++) {
    const key = localStorage.key(i);
    if (!key?.startsWith(PREFIX)) continue;
    const value = localStorage.getItem(key);
    if (value !== null) data[key] = value;
  }
  return data;
}

/** Download a backup file. */
export function downloadBackup() {
  const file: BackupFile = { app: APP, version: VERSION, exportedAt: new Date().toISOString(), data: collect() };
  const blob = new Blob([JSON.stringify(file, null, 2)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `vizorax-progress-${new Date().toISOString().slice(0, 10)}.json`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

/** Check a parsed file and return its data, or an error message. */
export function parseBackup(text: string): { data?: Record<string, string>; error?: string } {
  if (text.length > MAX_BYTES) return { error: 'This file is too large to be a VizoraX backup.' };
  let parsed: unknown;
  try {
    parsed = JSON.parse(text);
  } catch {
    return { error: 'This file is not a VizoraX backup (it is not valid JSON).' };
  }
  const f = parsed as Partial<BackupFile> | null;
  if (!f || (f.app !== APP && !OLD_APPS.includes(f.app ?? '')) || typeof f.data !== 'object' || f.data === null || Array.isArray(f.data)) {
    return { error: 'This file is not a VizoraX backup.' };
  }
  if (typeof f.version !== 'number' || f.version > VERSION) {
    return { error: 'This backup was made by a newer version of VizoraX.' };
  }
  const data: Record<string, string> = {};
  for (const [k, v] of Object.entries(f.data)) {
    // Only our own keys, and only text values: nothing else is written.
    if (k.startsWith(PREFIX) && typeof v === 'string') data[k] = v;
  }
  return { data };
}

/** Replace this browser's VizoraX data with a backup. Returns the number of entries restored. */
export function restoreBackup(data: Record<string, string>): number {
  for (const key of Object.keys(collect())) localStorage.removeItem(key);
  for (const [k, v] of Object.entries(data)) localStorage.setItem(k, v);
  progressStore.reload();
  return Object.keys(data).length;
}
