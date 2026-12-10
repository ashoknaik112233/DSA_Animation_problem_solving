## Intuition

Only the order of distances matters, so compare `x² + y²` (no square root needed). We need the `k` smallest of `n` numbers, which does not require sorting all of them.

## Brute force idea

Sort all points by squared distance and take the first `k`. O(n log n).

## Better idea

Keep a max-heap of the `k` closest points seen so far (by negated distance). A new point replaces the farthest one if it is closer. O(n log k).

## Optimal idea

Quickselect: partition the points around a pivot distance so closer points go left; recurse only into the side that contains position `k`. O(n) on average.

## Dry run

Better solution on Example 1 (`k = 2`, heap by distance):

| point | dist² | heap after |
|---|---|---|
| [3, 3] | 18 | 18 |
| [5, -1] | 26 | 18, 26 |
| [-2, 4] | 20 | 18, 20 (26 out) |
| [1, 1] | 2 | 2, 18 (20 out) |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n log n) | O(n) |
| Better | O(n log k) | O(k) |
| Optimal | O(n) on average | O(1) extra (in-place partition) |

## Common pitfalls

- Taking square roots and comparing floats unnecessarily.
- Using a min-heap of all points, which is O(n log n).
- In quickselect, recursing into both sides.

## Similar problems

- Kth Largest Element in an Array
- Top K Frequent Elements
- Find K Closest Elements
