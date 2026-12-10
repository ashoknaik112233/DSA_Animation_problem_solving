## Intuition

The last move into a cell comes from above or from the left, so `paths(r, c) = paths(r - 1, c) + paths(r, c - 1)`, with 1 path along the top row and left column.

## Brute force idea

Recursion on that formula, which walks every path: O(2^(m+n)).

## Better idea

Fill a table row by row: O(m·n) time. Only the previous row is needed, so one row of memory is enough.

## Optimal idea

Every route is `m + n - 2` moves of which `m - 1` are down. The count is the binomial coefficient C(m + n - 2, m - 1), computed in O(min(m, n)) multiplications.

## Dry run

Better solution for `m = 3`, `n = 4`:

| row | values |
|---|---|
| 0 | 1 1 1 1 |
| 1 | 1 2 3 4 |
| 2 | 1 3 6 10 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2^(m + n)) | O(m + n) |
| Better | O(m * n) | O(n) |
| Optimal | O(min(m, n)) | O(1) |

## Common pitfalls

- Mixing up rows and columns (the answer is symmetric, but the indexing is not).
- Using floating-point division in the binomial formula.
- Forgetting the single-row or single-column grid.

## Similar problems

- Unique Paths II
- Minimum Path Sum
- Dungeon Game
