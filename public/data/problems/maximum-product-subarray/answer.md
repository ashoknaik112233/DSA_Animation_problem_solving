## Intuition

A negative number turns the **smallest** product into the **largest**. So for every position keep both the largest and the smallest product of a subarray ending there.

## Brute force idea

Compute the product of every subarray from scratch. O(n³).

## Better idea

For each start, extend to the right while multiplying a running product. O(n²).

## Optimal idea

One pass keeping `hi` and `lo`, the largest and smallest products ending at the current element: the new values are the max and min of `x`, `hi·x` and `lo·x`. O(n) time, O(1) memory.

## Dry run

Optimal solution on `[-1, 4, -3, 0, 5]`:

| x | hi | lo | best |
|---|---|---|---|
| -1 | -1 | -1 | -1 |
| 4 | 4 | -4 | 4 |
| -3 | 12 | -12 | 12 |
| 0 | 0 | 0 | 12 |
| 5 | 5 | 0 | 12 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^3) | O(1) |
| Better | O(n^2) | O(1) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Tracking only the maximum, which misses two negatives multiplying to a big positive.
- Updating `hi` before using its old value to compute `lo`.
- Starting `best` at 0, which is wrong for `[-2]`.

## Similar problems

- Maximum Subarray
- Product of Array Except Self
- Maximum Product of Three Numbers
