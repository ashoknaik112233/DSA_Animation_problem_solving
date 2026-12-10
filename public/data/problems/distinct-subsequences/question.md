How many different ways can you cross out letters of `s` so that what remains is exactly `t`? Two ways differ if they keep different positions.

### Examples

**Example 1**
Input: `s = "banana"`, `t = "ban"`
Output: `3`
Why: b with (a₁, n₂), (a₁, n₄) or (a₃, n₄).

**Example 2**
Input: `s = "aaa"`, `t = "a"`
Output: `3`

**Example 3**
Input: `s = "abc"`, `t = "abcd"`
Output: `0`

### Constraints

- `1 ≤ len(s), len(t) ≤ 1000`; the answer fits in 32 bits.
