## Intuition

Removing the fewest is the same as **keeping the most**. Among talks that could come next, keeping the one that **ends earliest** never hurts: it leaves the most time for everything after.

## Brute force idea

Try every subset, keep the largest one without overlaps, and return `n - size`. O(2ⁿ·n).

## Better idea

Sort by start; `keep[i]` is the longest compatible chain ending with talk `i` (like LIS). O(n²).

## Optimal idea

Sort by end and greedily keep each talk that starts at or after the end of the last kept one. O(n log n).

## Dry run

Optimal solution on Example 1 (sorted by end: [2,3] [1,4] [3,5] [6,7]):

| talk | starts ≥ last end? | kept | removed |
|---|---|---|---|
| [2,3] | yes | 1 | 0 |
| [1,4] | 1 < 3 | 1 | 1 |
| [3,5] | 3 ≥ 3 | 2 | 1 |
| [6,7] | yes | 3 | 1 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2^n * n log n) | O(n) |
| Better | O(n^2) | O(n) |
| Optimal | O(n log n) | O(1) extra |

## Common pitfalls

- Sorting by start and keeping the earliest start (a long early talk blocks everything).
- Counting touching talks as overlapping.
- Returning the number kept instead of the number removed.

## Similar problems

- Minimum Number of Arrows to Burst Balloons
- Merge Intervals
- Maximum Length of Pair Chain
