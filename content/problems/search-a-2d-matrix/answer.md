## Intuition

Because every row continues where the previous one stopped, reading the grid row by row gives **one sorted list** of `m·n` numbers. Index `k` of that list is cell `(k // n, k % n)`.

## Brute force idea

Look at every cell. O(m·n).

## Better idea

Walk down the rows until one ends with a value `≥ target`; only that row can hold it. Binary-search inside it. O(m + log n).

## Optimal idea

Binary search over positions `0 … m·n - 1`, converting each middle position to `(row, col)`. O(log(m·n)) time, O(1) space.

## Dry run

Optimal solution on Example 1, `target = 21` (n = 4):

| lo | hi | mid | cell | value | action |
|---|---|---|---|---|---|
| 0 | 11 | 5 | (1,1) | 15 | lo = 6 |
| 6 | 11 | 8 | (2,0) | 30 | hi = 7 |
| 6 | 7 | 6 | (1,2) | 21 | found |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(m * n) | O(1) |
| Better | O(m + log n) | O(1) |
| Optimal | O(log(m * n)) | O(1) |

## Common pitfalls

- Converting with `mid // m` instead of `mid // n` (divide by the number of **columns**).
- Searching the first row whose first value is ≤ target without checking it is the last such row.
- Forgetting an empty-matrix check if inputs allow it.

## Similar problems

- Search a 2D Matrix II
- Binary Search
- Kth Smallest Element in a Sorted Matrix
