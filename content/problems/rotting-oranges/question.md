A crate of oranges is laid out as a grid: `0` is empty, `1` is a fresh orange and `2` is a rotten one. Every minute, each rotten orange rots the fresh oranges directly up, down, left and right of it.

Return the number of minutes until no fresh orange is left, or `-1` if some orange can never rot.

### Examples

**Example 1**
Input: `grid = [[2,1,0],[1,1,0],[0,1,1]]`
Output: `4`

**Example 2**
Input: `grid = [[2,0,1]]`
Output: `-1`
Why: the orange at the right is cut off by the empty cell.

**Example 3**
Input: `grid = [[0,2]]`
Output: `0`

### Constraints

- The grid is at most 10 × 10.
