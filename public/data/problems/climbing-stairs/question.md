A kid racing up a staircase can take either one step or two steps at a time, and wonders how many different ways there are to reach the top.

Given the number of steps `n`, return how many distinct sequences of 1-step and 2-step moves land exactly on step `n`. Two sequences are different if they differ in at least one move.

### Examples

**Example 1**
Input: `n = 5`
Output: `8`
Why: for instance `1+1+1+1+1`, `2+2+1`, `1+2+2`, `2+1+2` … eight sequences in total.

**Example 2**
Input: `n = 1`
Output: `1`
Why: a single 1-step move.

**Example 3**
Input: `n = 4`
Output: `5`
Why: `1+1+1+1`, `2+1+1`, `1+2+1`, `1+1+2` and `2+2`.

### Constraints

- `1 ≤ n ≤ 45`.
