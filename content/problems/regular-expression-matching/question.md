Build a tiny pattern matcher. In the pattern `p`, `.` matches any single letter and `x*` matches **zero or more** copies of the letter before the star (`.*` matches anything). The pattern must match the **whole** string `s`.

### Examples

**Example 1**
Input: `s = "abbb"`, `p = "ab*"`
Output: `True`

**Example 2**
Input: `s = "ac"`, `p = ".*c"`
Output: `True`

**Example 3**
Input: `s = "aa"`, `p = "a"`
Output: `False`
Why: the pattern covers only one letter.

### Constraints

- `len(s) ≤ 20`, `len(p) ≤ 20`; every `*` follows a letter or `.`.
