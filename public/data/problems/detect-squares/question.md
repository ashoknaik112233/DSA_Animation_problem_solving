Design a tool that stores points on a grid and counts **axis-aligned squares** (sides parallel to the axes, positive area). Duplicate points count separately.

Support `add([x, y])` and `count([x, y])`, which returns how many ways to pick three stored points that form such a square with the query point. `solve(ops, args)` returns `None` for each `add` and the number for each `count`.

### Examples

**Example 1**
Input: `ops = ["add", "add", "add", "count", "count", "add", "count"]`, `args = [[1,1], [1,3], [3,1], [3,3], [2,2], [3,1], [3,3]]`
Output: `[None, None, None, 1, 0, None, 2]`
Why: after the second (3, 1), either copy can complete the square.

**Example 2**
Input: `ops = ["count"]`, `args = [[0,0]]`
Output: `[0]`

**Example 3**
Input: `ops = ["add", "add", "add", "count"]`, `args = [[0,0], [0,2], [2,0], [2,0]]`
Output: `[None, None, None, 0]`
Why: the only possible square would need (2, 2), which was never added. The stored (2, 0) is the query point itself, and a square needs positive area.

### Constraints

- Coordinates between 0 and 1000; up to 3000 calls.
