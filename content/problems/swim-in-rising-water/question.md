A square pool has a floor of tiles at different heights `grid[r][c]` (all distinct, from `0` to `n² - 1`). At time `t` the water level is `t`, and you can swim between adjacent tiles (up, down, left, right) whose heights are both at most `t`. Swimming itself takes no time.

Return the earliest time you can get from the top-left tile to the bottom-right tile.

### Examples

**Example 1**
Input: `grid = [[0,6,5],[1,8,4],[2,7,3]]`
Output: `6`
Why: the route 0 → 6 → 5 → 4 → 3 never goes above 6; the left route has to cross the 7.

**Example 2**
Input: `grid = [[0]]`
Output: `0`

**Example 3**
Input: `grid = [[0,2],[1,3]]`
Output: `3`

### Constraints

- `1 ≤ n ≤ 50`.
