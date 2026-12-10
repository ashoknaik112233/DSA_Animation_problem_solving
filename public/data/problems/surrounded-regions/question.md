In a game of capture on a grid, `"O"` stones that are completely **enclosed** by `"X"` stones are captured and turned into `"X"`. A group of `"O"`s (connected up, down, left, right) escapes capture if any of its cells lies on the board's edge.

Given the `board`, capture every enclosed region and return the board.

### Examples

**Example 1**
Input: `board = [["X","X","X","X","X"],["X","O","X","O","X"],["X","O","X","O","O"],["X","X","X","X","X"]]`
Output: `[["X","X","X","X","X"],["X","X","X","O","X"],["X","X","X","O","O"],["X","X","X","X","X"]]`
Why: the left group is enclosed; the right group reaches the edge at (2,4).

**Example 2**
Input: `board = [["O"]]`
Output: `[["O"]]`

**Example 3**
Input: `board = [["X","X","X"],["X","O","X"],["X","X","X"]]`
Output: `[["X","X","X"],["X","X","X"],["X","X","X"]]`

### Constraints

- The board is at most 200 × 200.
