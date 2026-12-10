import { beforeEach, describe, expect, it } from 'vitest';
import { parseBackup } from '../../src/lib/backup';
import { pickTopic, problemHref, rememberTopic } from '../../src/lib/topicContext';
import type { Topic } from '../../src/lib/types';

// A minimal in-memory localStorage for the node test environment.
class MemoryStorage {
  private m = new Map<string, string>();
  get length() {
    return this.m.size;
  }
  key(i: number) {
    return [...this.m.keys()][i] ?? null;
  }
  getItem(k: string) {
    return this.m.get(k) ?? null;
  }
  setItem(k: string, v: string) {
    this.m.set(k, String(v));
  }
  removeItem(k: string) {
    this.m.delete(k);
  }
  clear() {
    this.m.clear();
  }
}

const topic = (slug: string): Topic => ({ slug, name: slug, blurb: '', order: 0, count: 1, contentCount: 1, coreCount: 1 });
const arrays = topic('arrays-hashing');
const sliding = topic('sliding-window');

beforeEach(() => {
  (globalThis as { localStorage?: unknown }).localStorage = new MemoryStorage();
});

describe('pickTopic', () => {
  it('prefers the station in the URL', () => {
    expect(pickTopic([sliding, arrays], 'arrays-hashing')).toBe(arrays);
  });

  it('falls back to the remembered station when the problem belongs to it', () => {
    rememberTopic('arrays-hashing');
    expect(pickTopic([sliding, arrays], null)).toBe(arrays);
  });

  it('ignores a URL station the problem is not part of', () => {
    expect(pickTopic([sliding, arrays], 'graphs')).toBe(sliding);
  });

  it('builds links that carry the station', () => {
    expect(problemHref('two-sum', 'arrays-hashing')).toBe('/problem/two-sum?topic=arrays-hashing');
    expect(problemHref('two-sum')).toBe('/problem/two-sum');
  });
});

describe('parseBackup', () => {
  const valid = { app: 'vizorax', version: 1, exportedAt: '2026-01-01', data: { 'codeflow:progress': '{}', 'other:key': 'x', 'codeflow:n': 5 } };

  it('accepts a backup and keeps only our own text entries', () => {
    expect(parseBackup(JSON.stringify(valid)).data).toEqual({ 'codeflow:progress': '{}' });
  });

  it('still accepts backups made under earlier names', () => {
    expect(parseBackup(JSON.stringify({ ...valid, app: 'code-flow' })).data).toEqual({ 'codeflow:progress': '{}' });
    expect(parseBackup(JSON.stringify({ ...valid, app: 'mindora' })).data).toEqual({ 'codeflow:progress': '{}' });
  });

  it('rejects files that are not VizoraX backups', () => {
    expect(parseBackup('not json').error).toBeDefined();
    expect(parseBackup('{"hello":1}').error).toBeDefined();
    expect(parseBackup(JSON.stringify({ ...valid, version: 99 })).error).toMatch(/newer version/);
  });
});
