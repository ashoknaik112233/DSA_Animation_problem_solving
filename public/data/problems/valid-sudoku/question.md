A puzzle app needs to reject broken boards before a player starts. A board is a square grid of size `k² × k²` split into `k × k` boxes (a classic board has `k = 3`, our examples use small `k = 2` boards with digits 1–4).

Given `board`, where each cell is a digit or `"."` for empty, return `True` if the filled cells break **no rule**:

- no digit appears twice in a row,
- no digit appears twice in a column,
- no digit appears twice inside a box.

The board does not need to be solvable; only the filled cells are checked.

### Examples

**Example 1**
Input: `board = [["1",".",".","4"],[".","4","1","."],["2",".",".","3"],[".","3","2","."]]`
Output: `True`

**Example 2**
Input: `board = [["1",".",".","4"],[".","1",".","."],[".",".",".","."],[".",".",".","."]]`
Output: `False`
Why: the top-left box holds two `1`s.

**Example 3**
Input: `board = [["3",".",".","."],[".",".",".","."],["3",".",".","."],[".",".",".","."]]`
Output: `False`
Why: column 0 holds two `3`s.

### Constraints

- The board is `k² × k²` with `k` between 2 and 3.
- Each cell is a digit from 1 to `k²` or `"."`.
