## Intuition

"No digit twice" is a **seen-before** question, and a set answers it in O(1). We need one set for every row, every column and every box; a cell belongs to exactly one of each.

## Brute force idea

For every filled cell, scan its whole row, its whole column and its whole box looking for another cell with the same digit. With `N = k²` that is O(N²) cells × O(N) checks = O(N³).

## Better idea

Validate each unit separately: for each row, put its digits into a fresh set and stop on a repeat; then the same for every column and every box. Each cell is read three times: O(N²) time, O(N) extra space.

## Optimal idea

One pass over the cells. Keep a set per row, per column and per box (box index `(r // k) * k + c // k`). For each digit, if it is already in any of its three sets the board is invalid; otherwise add it to all three. O(N²) time and every cell is read once.

## Dry run

Optimal solution on Example 2 (`k = 2`):

| cell | digit | box | conflict? |
|---|---|---|---|
| (0,0) | 1 | 0 | no |
| (0,3) | 4 | 1 | no |
| (1,1) | 1 | 0 | **yes**: box 0 already has 1 → `False` |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(N^3) for an N x N board | O(1) |
| Better | O(N^2) | O(N) |
| Optimal | O(N^2) | O(N^2) |

## Common pitfalls

- Getting the box index wrong: it is `(r // k) * k + c // k`, not `r // k + c // k`.
- Counting empty cells `"."` as a digit.
- Trying to solve the puzzle: only existing digits matter.

## Similar problems

- Sudoku Solver
- N-Queens
- Set Matrix Zeroes
