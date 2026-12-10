## Intuition

A run is defined by its **smallest value**: `x` starts a run exactly when `x - 1` is not present. If membership checks are O(1), we can walk forward from each start and never walk the same run twice.

## Brute force idea

For every value `x`, keep checking whether `x + 1`, `x + 2`, … are in the list (each check scans the list). O(n) starts × O(n) steps × O(n) scan = O(n³) in the worst case.

## Better idea

Sort the numbers. Consecutive values are now neighbours: scan once, extend the current run when the next value is exactly one bigger, skip duplicates, reset otherwise. O(n log n).

## Optimal idea

Put everything in a set. For each value that has **no** left neighbour (`x - 1` not in the set), count upward while `x + 1` is in the set. Each value is touched at most twice, so O(n).

## Dry run

Optimal solution on `[9, 1, 4, 7, 3, 2, 8]`:

| x | x-1 in set? | run counted | best |
|---|---|---|---|
| 9 | yes (8) | skip | 0 |
| 1 | no | 1,2,3,4 → 4 | 4 |
| 4, 3, 2, 8 | yes | skip | 4 |
| 7 | no | 7,8,9 → 3 | 4 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^3) | O(1) |
| Better | O(n log n) | O(n) for the sorted copy |
| Optimal | O(n) | O(n) |

## Common pitfalls

- Starting a count from every value, which makes the set solution O(n²) again.
- Breaking the sorted scan on duplicates instead of skipping them.
- Returning 1 for an empty list.

## Similar problems

- Binary Tree Longest Consecutive Sequence
- Consecutive Characters
- Missing Number
