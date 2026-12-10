A building plan is a grid: `-1` is a wall, `0` is an exit gate and `2147483647` (call it INF) is an empty room. Fill each empty room with the number of steps (up, down, left, right) to its **nearest** gate. Rooms that cannot reach any gate stay INF.

Modify `rooms` in place and return it.

### Examples

**Example 1**
Input: `rooms = [[INF,-1,0,INF],[INF,INF,INF,INF],[0,-1,INF,-1]]`
Output: `[[2,-1,0,1],[1,2,1,2],[0,-1,2,-1]]`

**Example 2**
Input: `rooms = [[INF]]`
Output: `[[INF]]`
Why: there is no gate.

**Example 3**
Input: `rooms = [[0,INF,INF]]`
Output: `[[0,1,2]]`

### Constraints

- The grid is at most 250 × 250.
