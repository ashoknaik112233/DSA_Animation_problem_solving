import { describe, expect, it } from 'vitest';
import { buildRun, cleanMessage, editableFrom, helperClasses, solutionMethod, splitHarness, starterCode } from '../../src/lib/userCode';

const BRUTE = `# Brute
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def solve(head):
    return head


# ---- cases ----
cases = [{'input': {'head': [1]}, 'expected': [1]}]
`;

describe('splitHarness', () => {
  it('splits a solution file at the cases marker', () => {
    const { solution, harness } = splitHarness(BRUTE);
    expect(solution).toContain('def solve(head)');
    expect(solution).not.toContain('cases =');
    expect(harness.startsWith('# ---- cases ----')).toBe(true);
  });

  it('treats a file without a marker as all solution', () => {
    expect(splitHarness('def solve(x):\n    return x\n')).toEqual({ solution: 'def solve(x):\n    return x\n', harness: '' });
  });
});

describe('helperClasses', () => {
  it('finds top-level helper classes but not Solution', () => {
    const found = helperClasses(`${BRUTE}\nclass Solution:\n    pass\n`);
    expect(found.map((c) => c.name)).toEqual(['ListNode']);
    expect(found[0].source).toContain('self.next = next');
  });
});

describe('solutionMethod', () => {
  it('finds the public method of a LeetCode class', () => {
    expect(solutionMethod('class Solution:\n    def _helper(self):\n        pass\n    def twoSum(self, nums, target):\n        pass\n')).toBe('twoSum');
  });

  it('returns null when the code already defines solve()', () => {
    expect(solutionMethod('def solve(nums):\n    pass\nclass Solution:\n    def f(self):\n        pass\n')).toBeNull();
  });
});

describe('buildRun', () => {
  it('keeps the learner code first so line numbers match the editor', () => {
    const { code } = buildRun('def solve(head):\n    return head', BRUTE, ['head']);
    expect(code.split('\n')[0]).toBe('def solve(head):');
    expect(code).toContain('# ---- cases ----');
  });

  it('puts imports, helper classes and a LeetCode wrapper in the prelude', () => {
    const { prelude } = buildRun('class Solution:\n    def reverseList(self, head):\n        return head', BRUTE, ['head']);
    expect(prelude).toContain('from typing import *');
    expect(prelude).toContain('class ListNode');
    expect(prelude).toContain('def solve(head):\n    return Solution().reverseList(head)');
  });
});

describe('helpers', () => {
  it('builds a starter with the right parameters', () => {
    expect(starterCode(['nums', 'target'])).toContain('def solve(nums, target):');
  });

  it('turns a built-in file into editable code without the cases', () => {
    expect(editableFrom(BRUTE)).not.toContain('# ---- cases ----');
  });

  it('removes the internal file name from Python errors', () => {
    expect(cleanMessage("expected ':' (<solution>, line 2)")).toBe("expected ':'");
  });
});
