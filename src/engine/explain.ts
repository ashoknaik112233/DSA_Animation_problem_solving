/**
 * Plain-language explanation of one step: "j moved 2 → 3", "seen[7] = 1",
 * "best stays 6", "return [0, 1]". Notes from notes.json take priority for
 * the headline; the automatic change list is always available as details.
 */
import { changesAt, nextInFrame, type VarChange } from './diff';
import type { Step } from './types';
import { asInt, repr } from './values';

export const POINTER_NAMES = new Set([
  'i', 'j', 'k', 'l', 'r', 'left', 'right', 'lo', 'hi', 'low', 'high', 'mid', 'start', 'end', 'slow', 'fast',
]);
const STACK_NAME = /^(stack|stk|st|queue|q|dq|deque|frontier)$/i;

export interface Explanation {
  /** Main sentence shown under the player. */
  title: string;
  /** Short change phrases ("seen[7] = 1"). */
  details: string[];
  /** Hand-written note for this line, if any. */
  note?: string;
  /** For if / while / for lines: how the condition went. */
  branch?: 'true' | 'false' | 'loop-next' | 'loop-done';
}

function indentOf(line: string) {
  return line.length - line.trimStart().length;
}

/** Last line (1-based) of the block that starts at `lineNo`. */
export function blockEnd(lines: string[], lineNo: number): number {
  const base = indentOf(lines[lineNo - 1] ?? '');
  let end = lineNo;
  for (let n = lineNo + 1; n <= lines.length; n++) {
    const text = lines[n - 1];
    if (!text.trim() || text.trim().startsWith('#')) continue;
    if (indentOf(text) <= base) break;
    end = n;
  }
  return end;
}

function describeChange(c: VarChange): string[] {
  const { name } = c;
  if (c.kind === 'removed') return [];
  if (c.kind === 'added') return [`${name} = ${repr(c.after, 48)}`];
  const before = c.before;
  const after = c.after;
  if (before && after && before.k === 'int' && after.k === 'int') {
    const a = asInt(before);
    const b = asInt(after);
    if (POINTER_NAMES.has(name)) return [`${name} moved ${a ?? before.v} → ${b ?? after.v}`];
    return [`${name}: ${before.v} → ${after.v}`];
  }
  if (c.appended?.length) {
    const verb = STACK_NAME.test(name) ? 'push' : 'append';
    return c.appended.map((v) => `${name}.${verb}(${repr(v, 32)})`);
  }
  if (c.popped?.length) return c.popped.reverse().map((v) => `${name}.pop() → ${repr(v, 32)}`);
  if (c.poppedFront?.length) return c.poppedFront.map((v) => `${name}.popleft() → ${repr(v, 32)}`);
  if (c.indices && c.indices.length > 0 && c.indices.length <= 3 && after?.k === 'list') {
    return c.indices.map((i) => `${name}[${i}] = ${repr(after.items[i], 32)}`);
  }
  if (c.keys || c.removedKeys) {
    const out = (c.keys ?? []).slice(0, 3).map((e) => `${name}[${repr(e.key, 24)}] = ${repr(e.value, 32)}`);
    out.push(...(c.removedKeys ?? []).slice(0, 2).map((k) => `del ${name}[${repr(k, 24)}]`));
    return out;
  }
  if (c.added || c.removed) {
    const out = (c.added ?? []).slice(0, 3).map((v) => `${name}.add(${repr(v, 32)})`);
    out.push(...(c.removed ?? []).slice(0, 3).map((v) => `${name}.remove(${repr(v, 32)})`));
    return out;
  }
  return [`${name} = ${repr(after, 48)}`];
}

const ASSIGN = /^\s*([A-Za-z_][\w]*(?:\s*,\s*[A-Za-z_][\w]*)*)\s*(?:[+\-*/%]|\/\/|\*\*)?=(?!=)/;

export function explainStep(steps: Step[], index: number, lines: string[], notes?: Record<string, string>): Explanation {
  const step = steps[index];
  if (!step) return { title: '', details: [] };
  const code = (lines[step.line - 1] ?? '').trim();
  const note = notes?.[String(step.line)];

  if (step.event === 'return') {
    const value = repr(step.returnValue, 60);
    const title = step.depth > 0 ? `${step.fn}(…) returns ${value} to its caller` : `return ${value}`;
    return { title, details: [], note };
  }
  if (step.event === 'call') {
    const callee = steps[index + 1]?.stack.at(-1);
    return { title: callee ? `Calling ${callee}` : `Calling a helper`, details: [], note };
  }

  const changes = Object.values(changesAt(steps, index));
  const details = changes.flatMap(describeChange);
  let branch: Explanation['branch'];
  const next = nextInFrame(steps, index);
  const keyword = code.split(/[\s(:]/)[0];

  if (keyword === 'if' || keyword === 'elif' || keyword === 'while') {
    const inside = next !== undefined && next.line > step.line && next.line <= blockEnd(lines, step.line);
    const returned = next?.event === 'return' && next.line === step.line;
    if (keyword === 'while') branch = inside ? 'true' : 'false';
    else if (!returned) branch = inside ? 'true' : 'false';
  } else if (keyword === 'for') {
    const loopVars = code.slice(3, code.indexOf(' in ')).split(',').map((s) => s.trim());
    const moved = changes.some((c) => loopVars.includes(c.name));
    const inside = next !== undefined && next.line > step.line && next.line <= blockEnd(lines, step.line);
    branch = inside && moved ? 'loop-next' : inside ? 'loop-next' : 'loop-done';
  }

  // "best stays 6": an assignment that did not change its target
  const m = ASSIGN.exec(code);
  if (m && keyword !== 'for') {
    for (const target of m[1].split(',').map((s) => s.trim())) {
      if (!changes.some((c) => c.name === target) && step.locals[target]) {
        details.push(`${target} stays ${repr(step.locals[target], 32)}`);
      }
    }
  }

  let title: string;
  if (branch === 'true') title = keyword === 'while' ? 'Condition holds – run the loop body' : 'Condition is true';
  else if (branch === 'false') title = keyword === 'while' ? 'Condition fails – the loop ends' : 'Condition is false – skip this block';
  else if (branch === 'loop-done') title = 'No items left – the loop is finished';
  else if (branch === 'loop-next') title = details.length ? `Next iteration: ${details.join(', ')}` : 'Next iteration';
  else if (details.length) title = details.join(', ');
  else if (/^(break)\b/.test(code)) title = 'Break out of the loop';
  else if (/^(continue)\b/.test(code)) title = 'Skip to the next iteration';
  else if (/^def\b/.test(code)) title = 'Define a helper function';
  else title = 'Nothing changed';

  return { title, details: branch === 'loop-next' ? [] : details, note, branch };
}
