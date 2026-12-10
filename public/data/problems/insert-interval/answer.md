## Intuition

The existing intervals fall into three groups: entirely **before** the new one, **overlapping** it, and entirely **after** it. Copy the first group, merge the second into the new interval, copy the third.

## Brute force idea

Append the new interval, sort everything again and run a full merge. O(n log n).

## Better idea

Find the insert position with binary search (the list is already sorted), insert there and do one merge pass. O(n).

## Optimal idea

One three-phase scan building the result directly: O(n), with no sort or insertion into the middle of a list.

## Dry run

Optimal solution on Example 1:

| interval | phase | result |
|---|---|---|
| [1,2] | before (2 < 3) | [1,2] |
| [4,5] | overlaps → new = [3,6] | [1,2] |
| [8,10] | after: add [3,6], then [8,10] | [1,2] [3,6] [8,10] |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n log n) | O(n) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(n) for the output |

## Common pitfalls

- Forgetting to add the merged new interval when nothing comes after it.
- Treating touching intervals (end == start) inconsistently.
- Modifying the input list while iterating over it.

## Similar problems

- Merge Intervals
- Non-overlapping Intervals
- Range Module
