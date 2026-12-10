## Intuition

Every round needs the **two largest** values from a collection that keeps changing. That is exactly what a max-heap is for.

## Brute force idea

Sort the stones every round, smash the last two, put the leftover back. O(n² log n).

## Better idea

Sort once, then insert each leftover stone into its sorted position with binary search. O(n²) because of the shifting.

## Optimal idea

Python's heap is a min-heap, so store negated weights. Pop two, push the difference if it is non-zero. O(n log n).

## Dry run

Optimal solution on `[3, 7, 2, 8, 1]`:

| round | heaviest two | leftover | stones after |
|---|---|---|---|
| 1 | 8, 7 | 1 | 3 2 1 1 |
| 2 | 3, 2 | 1 | 1 1 1 |
| 3 | 1, 1 | 0 | 1 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2 log n) | O(n) |
| Better | O(n^2) | O(n) |
| Optimal | O(n log n) | O(n) |

## Common pitfalls

- Forgetting to negate values in a min-heap.
- Pushing a zero-weight stone back.
- Returning `None` instead of `0` when no stones remain.

## Similar problems

- Kth Largest Element in an Array
- Last Stone Weight II
- Minimum Cost to Connect Sticks
