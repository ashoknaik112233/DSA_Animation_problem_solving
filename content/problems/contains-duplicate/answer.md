## Intuition

A duplicate exists exactly when some value meets an *equal* value somewhere else. We can look for that meeting by comparing everything with everything, by putting equal values next to each other (sorting), or by remembering what we have already met (a set).

## Brute force idea

Compare every pair `(i, j)` with `i < j`. If any pair is equal, answer `True`. That is O(n²) comparisons with no extra memory.

## Better idea

Sort a copy of the list. Equal values become neighbours, so one pass comparing `arr[i]` with `arr[i - 1]` is enough. The sort dominates: O(n log n) time.

## Optimal idea

Keep a set of values seen so far. For each `x`, if `x` is already in the set we found a repeat; otherwise add it. Set lookups are O(1) on average, so the scan is O(n), and it stops at the first repeat.

## Dry run

Optimal solution on `nums = [8, 3, 5, 1, 9, 5]`:

| step | x | x in seen? | seen after |
|---|---|---|---|
| 1 | 8 | no | {8} |
| 2 | 3 | no | {8, 3} |
| 3 | 5 | no | {8, 3, 5} |
| 4 | 1 | no | {8, 3, 5, 1} |
| 5 | 9 | no | {8, 3, 5, 1, 9} |
| 6 | 5 | **yes** | return `True` |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n²) | O(1) |
| Better | O(n log n) | O(n) for the sorted copy (O(1) if sorting in place is allowed) |
| Optimal | O(n) | O(n) |

## Common pitfalls

- Comparing a position with itself in the brute force (`j` must start at `i + 1`).
- Sorting the caller's list in place when they did not expect it to change.
- `len(set(nums)) != len(nums)` is correct but always builds the whole set; the loop can stop early.

## Similar problems

- Contains Duplicate II
- Contains Duplicate III
- Find the Duplicate Number
- Single Number
