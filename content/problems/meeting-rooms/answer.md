## Intuition

Put the meetings in order of start time. If any meeting starts **before the previous one ends**, there's a clash; otherwise there isn't.

## Brute force idea

Mark every minute each meeting occupies on a timeline and report a clash when a minute is marked twice. O(total meeting length).

## Better idea

Compare every pair of meetings for overlap. O(n²).

## Optimal idea

Sort by start and compare each meeting with the one before it. O(n log n).

## Dry run

Optimal solution on `[[1,5],[4,8]]`:

| meeting | previous end | clash? |
|---|---|---|
| [1,5] | – | no |
| [4,8] | 5 | 4 < 5 → yes |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(total meeting length) | O(total meeting length) |
| Better | O(n^2) | O(1) |
| Optimal | O(n log n) | O(1) extra |

## Common pitfalls

- Treating back-to-back meetings as a clash.
- Comparing only with the first meeting instead of the previous one.
- Forgetting to sort.

## Similar problems

- Meeting Rooms II
- Merge Intervals
- Non-overlapping Intervals
