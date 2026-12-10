A secret message maps letters to numbers: `A = 1`, `B = 2`, …, `Z = 26`. The digits were written down with no separators.

Given a digit string `s`, return how many different letter messages it could be. A group may not start with `0` (so `"06"` is not 6).

### Examples

**Example 1**
Input: `s = "1213"`
Output: `5`
Why: 1·2·1·3, 12·1·3, 1·21·3, 1·2·13, 12·13.

**Example 2**
Input: `s = "06"`
Output: `0`

**Example 3**
Input: `s = "10"`
Output: `1`
Why: only "J" (10).

### Constraints

- `1 ≤ len(s) ≤ 100`; digits only.
