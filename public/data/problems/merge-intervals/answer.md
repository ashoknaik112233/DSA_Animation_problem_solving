## Intuition

Sort by start. Then an interval either overlaps the **last** merged interval (extend its end) or starts after it (begin a new one). No earlier interval can be affected.

## Brute force idea

Repeatedly look for any overlapping pair, merge it, and start over, until no pair overlaps. O(n³).

## Better idea

Sort, then sweep while appending to a new result list. O(n log n).

## Optimal idea

Sort, then sweep while writing merged intervals back into the same list with a write pointer, and cut the list at the end. O(n log n) time, O(1) extra memory beyond the sort.

## Dry run

Better solution on Example 1 (sorted: [1,4] [2,3] [5,7] [6,9]):

| interval | overlaps last? | result |
|---|---|---|
| [1,4] | – | [1,4] |
| [2,3] | yes | [1,4] |
| [5,7] | no | [1,4] [5,7] |
| [6,9] | yes | [1,4] [5,9] |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^3) | O(n) |
| Better | O(n log n) | O(n) |
| Optimal | O(n log n) | O(1) extra besides the sort |

## Common pitfalls

- Forgetting to sort first.
- Setting the end to the new interval's end instead of the max (fails for [1,4] then [2,3]).
- Treating touching intervals as separate.

## Similar problems

- Insert Interval
- Meeting Rooms II
- Non-overlapping Intervals
