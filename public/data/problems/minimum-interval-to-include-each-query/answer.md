## Intuition

Answer the queries **in increasing order** instead of the order given. Then intervals become relevant in order of their left end, and once an interval's right end has passed it is useless for every later query.

## Brute force idea

For every query, scan every interval and keep the smallest that contains it. O(n·q).

## Better idea

Sort intervals by size once; for each query, the first interval in that order that contains it is the answer. Still O(n·q) in the worst case, but queries stop early.

## Optimal idea

Sort intervals by left end and queries by value. For each query, push every interval that has started onto a heap keyed by size, pop intervals that have already ended, and read the top. O((n + q) log n).

## Dry run

Optimal solution on Example 1 (queries sorted: 1, 3, 6, 9):

| query | pushed | popped (ended) | top size |
|---|---|---|---|
| 1 | [1,8] | – | 8 |
| 3 | [2,5] | – | 4 |
| 6 | [6,7] | [2,5] | 2 |
| 9 | – | [6,7], [1,8] | -1 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * q) | O(q) |
| Better | O(n log n + n * q) | O(n + q) |
| Optimal | O((n + q) log n) | O(n + q) |

## Common pitfalls

- Forgetting the `+ 1` in the size (intervals are inclusive).
- Returning answers in sorted-query order instead of the original order.
- Popping intervals that start after the query instead of those that ended before it.

## Similar problems

- Meeting Rooms II
- Merge Intervals
- Most Profit Assigning Work
