A CPU runs one task per time unit. Tasks are labelled with letters, and two runs of the **same** label must be at least `n` units apart; the CPU may sit idle in between.

Given the `tasks` and `n`, return the minimum number of time units needed to finish all tasks (in any order).

### Examples

**Example 1**
Input: `tasks = ["A", "A", "A", "B", "B", "C"]`, `n = 2`
Output: `7`
Why: `A B C A B idle A`.

**Example 2**
Input: `tasks = ["A", "B", "A"]`, `n = 0`
Output: `3`

**Example 3**
Input: `tasks = ["X", "X", "X", "Y", "Y", "Y"]`, `n = 3`
Output: `10`
Why: `X Y idle idle X Y idle idle X Y`.

### Constraints

- Up to 10⁴ tasks, uppercase letters; `0 ≤ n ≤ 100`.
