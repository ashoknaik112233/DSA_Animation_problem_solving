Two people dictate their messages `s1` and `s2` to one typist, who mixes them letter by letter but keeps each message's letters **in order**.

Return `True` if `s3` could be the typist's result: an interleaving of `s1` and `s2` that uses every letter of both.

### Examples

**Example 1**
Input: `s1 = "aab"`, `s2 = "axy"`, `s3 = "aaxaby"`
Output: `True`
Why: a(s1) a(s2) x(s2) a(s1) b(s1) y(s2).

**Example 2**
Input: `s1 = "aab"`, `s2 = "axy"`, `s3 = "abaaxy"`
Output: `False`

**Example 3**
Input: `s1 = ""`, `s2 = ""`, `s3 = ""`
Output: `True`

### Constraints

- `len(s1), len(s2) ≤ 100`; `len(s3) ≤ 200`.
