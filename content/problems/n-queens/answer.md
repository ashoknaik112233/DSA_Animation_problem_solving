## Intuition

Exactly one queen goes in each row. Place them row by row; a square `(r, c)` is safe if no earlier queen uses column `c`, diagonal `r - c`, or anti-diagonal `r + c`.

## Brute force idea

Every solution is a permutation of columns (one per row). Generate all `n!` permutations and keep those with no two queens on a diagonal. O(n!·n²).

## Better idea

Backtracking row by row; for each candidate column, compare it with every queen already placed. Bad partial boards are abandoned early. O(n!·n).

## Optimal idea

Backtracking with three sets (`cols`, `diag = r - c`, `anti = r + c`): each check is O(1), and placing or removing a queen updates the sets. O(n!) in the worst case with tiny constant work.

## Dry run

Optimal solution, `n = 4`, first solution:

| row | column tried | safe? | placed |
|---|---|---|---|
| 0 | 0 | yes | … dead end later, back up |
| 0 | 1 | yes | (0,1) |
| 1 | 3 | yes | (1,3) |
| 2 | 0 | yes | (2,0) |
| 3 | 2 | yes | (3,2) → solution |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n! * n^2) | O(n) |
| Better | O(n! * n) | O(n) |
| Optimal | O(n!) | O(n) |

## Common pitfalls

- Mixing up the diagonal keys (`r - c` vs `r + c`).
- Forgetting to remove a queen from the sets when backtracking.
- Returning the board as a list of lists instead of strings.

## Similar problems

- N-Queens II
- Sudoku Solver
- Grid Illumination
