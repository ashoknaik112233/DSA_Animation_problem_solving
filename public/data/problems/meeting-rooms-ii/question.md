An office receives meeting requests `intervals`, each `[start, end]`. What is the **minimum number of rooms** needed so every meeting has a room? A room freed at time `t` can host a meeting starting at `t`.

### Examples

**Example 1**
Input: `intervals = [[1,5],[2,6],[4,9],[7,8]]`
Output: `3`
Why: at time 4 the first three meetings are all running.

**Example 2**
Input: `intervals = [[3,4]]`
Output: `1`

**Example 3**
Input: `intervals = [[1,3],[3,5]]`
Output: `1`

### Constraints

- Up to 10⁴ meetings.
