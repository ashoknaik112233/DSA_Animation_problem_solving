Place `n` chess queens on an `n × n` board so that **no two attack each other** (no shared row, column or diagonal).

Given `n`, return every distinct solution. Each solution is a list of `n` strings, one per row, with `Q` for a queen and `.` for an empty square.

### Examples

**Example 1**
Input: `n = 4`
Output: `[[".Q..", "...Q", "Q...", "..Q."], ["..Q.", "Q...", "...Q", ".Q.."]]`

**Example 2**
Input: `n = 1`
Output: `[["Q"]]`

**Example 3**
Input: `n = 3`
Output: `[]`

### Constraints

- `1 ≤ n ≤ 9`.
