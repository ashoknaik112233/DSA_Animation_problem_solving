A code editor highlights a line in red when its brackets do not close properly.

Given a string `s` made only of the characters `(`, `)`, `[`, `]`, `{` and `}`, return `True` if every bracket is closed by a bracket of the **same type**, closings happen in the **reverse order** of openings, and no closing bracket appears without a matching opener. Otherwise return `False`.

### Examples

**Example 1**
Input: `s = "{[()()]}"`
Output: `True`
Why: each bracket closes the most recent one still open.

**Example 2**
Input: `s = "{(])}"`
Output: `False`
Why: `]` arrives while `(` is the innermost open bracket.

**Example 3**
Input: `s = "[{}]("`
Output: `False`
Why: the final `(` is never closed.

### Constraints

- `s` has between 1 and 10⁴ characters.
- `s` contains only the six bracket characters.
