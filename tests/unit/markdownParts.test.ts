import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { buildHints, splitExamples, splitSections } from '../../src/lib/markdownParts';

const QUESTION = `Intro text.

### Examples

**Example 1**
Input: \`nums = [1, 2]\`
Output: \`3\`
Why: one plus two.

**Example 2**
Same numbers, \`k = 2\`
Output: \`5\`

### Constraints

- Small.
`;

describe('splitExamples', () => {
  it('reads Input / Output / Why rows for each example', () => {
    const parts = splitExamples(QUESTION);
    expect(parts).not.toBeNull();
    expect(parts!.examples).toHaveLength(2);
    expect(parts!.examples[0].rows.map((r) => r.label)).toEqual(['Input', 'Output', 'Why']);
    expect(parts!.before.trim()).toBe('Intro text.');
    expect(parts!.after).toContain('### Constraints');
  });

  it('treats an unlabelled first line as the input', () => {
    expect(splitExamples(QUESTION)!.examples[1].rows[0]).toEqual({ label: 'Input', text: 'Same numbers, `k = 2`' });
  });

  it('returns null for text that does not follow the format', () => {
    expect(splitExamples('### Examples\n\nJust a sentence.\n')).toBeNull();
    expect(splitExamples('No examples here.')).toBeNull();
  });
});

describe('splitSections and buildHints', () => {
  const answer = '## Intuition\nThe key.\n\n## Brute force idea\nTry everything.\n\n## Optimal idea\nBe clever.\n';

  it('splits by ## headings', () => {
    expect(splitSections(answer).map((s) => s.heading)).toEqual(['Intuition', 'Brute force idea', 'Optimal idea']);
  });

  it('orders hints from least to most revealing', () => {
    expect(buildHints(answer, 'Hash map').map((h) => h.title)).toEqual(['The pattern', 'A first approach', 'The key insight']);
  });
});

describe('every problem in content/', () => {
  const root = join(__dirname, '../../content/problems');
  const slugs = readdirSync(root);

  it('has examples that render as cards', () => {
    const broken = slugs.filter((s) => !splitExamples(readFileSync(join(root, s, 'question.md'), 'utf8')));
    expect(broken).toEqual([]);
  });

  it('has all three hints', () => {
    const short = slugs.filter((s) => {
      const meta = JSON.parse(readFileSync(join(root, s, 'meta.json'), 'utf8')) as { pattern?: string };
      return buildHints(readFileSync(join(root, s, 'answer.md'), 'utf8'), meta.pattern).length !== 3;
    });
    expect(short).toEqual([]);
  });
});
