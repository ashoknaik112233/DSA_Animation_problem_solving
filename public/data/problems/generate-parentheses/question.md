A code formatter needs every possible way to write `n` pairs of round brackets so that they are **properly nested**.

Given `n`, return all well-formed strings made of `n` opening and `n` closing brackets. Any order is accepted.

### Examples

**Example 1**
Input: `n = 3`
Output: `["((()))", "(()())", "(())()", "()(())", "()()()"]`

**Example 2**
Input: `n = 1`
Output: `["()"]`

**Example 3**
Input: `n = 2`
Output: `["(())", "()()"]`

### Constraints

- `1 ≤ n ≤ 8`.
