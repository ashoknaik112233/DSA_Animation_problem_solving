A string contains `(`, `)` and `*`. Each `*` is a wildcard that can be read as `(`, `)` or nothing.

Return `True` if some reading of the stars makes the brackets balanced.

### Examples

**Example 1**
Input: `s = "(*))"`
Output: `True`
Why: read the star as `(`.

**Example 2**
Input: `s = "(()*"`
Output: `True`

**Example 3**
Input: `s = "*)("`
Output: `False`
Why: the last `(` can never be closed.

### Constraints

- `1 ≤ len(s) ≤ 100`.
