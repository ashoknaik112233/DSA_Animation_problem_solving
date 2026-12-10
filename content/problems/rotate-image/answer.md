## Intuition

After a clockwise turn, the cell at `(r, c)` moves to `(c, n - 1 - r)`. That move is the same as a **transpose** (swap across the main diagonal) followed by **reversing each row**.

## Brute force idea

Build a new matrix with `new[c][n - 1 - r] = old[r][c]` and copy it back. O(n²) time and O(n²) extra memory.

## Better idea

Transpose in place, then reverse each row in place. O(n²) time, O(1) extra memory, two passes.

## Optimal idea

Rotate ring by ring: for each cell in the top-left quarter, move the four cells it is linked with in one 4-way swap. O(n²) time, O(1) memory, one pass over n²/4 cells.

## Dry run

Better solution on `[[2,4,6],[1,3,5],[9,8,7]]`:

| step | matrix |
|---|---|
| transpose | [2,1,9] [4,3,8] [6,5,7] |
| reverse rows | [9,1,2] [8,3,4] [7,5,6] |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(n^2) |
| Better | O(n^2) | O(1) |
| Optimal | O(n^2) | O(1) |

## Common pitfalls

- Transposing the whole matrix (both triangles), which swaps everything back.
- Reversing columns instead of rows, which turns the picture anticlockwise.
- Returning a new matrix when the change must be in place.

## Similar problems

- Spiral Matrix
- Set Matrix Zeroes
- Determine Whether Matrix Can Be Obtained By Rotation
