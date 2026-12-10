## Intuition

Treat each value as a pointer: from index `i` go to index `nums[i]`. Every value is a valid index, so the walk never ends, and because two indices point to the **same** value, the walk enters a cycle whose entrance is the duplicate.

## Brute force idea

Compare every pair of positions. O(n²) time, O(1) space.

## Better idea

Remember seen values in a set and return the first repeat. O(n) time but O(n) space.

## Optimal idea

Floyd's cycle detection on the index walk: find a meeting point with slow/fast pointers, then move one pointer back to the start; where they meet again is the cycle entrance, the duplicate. O(n) time, O(1) space, no changes to `nums`.

## Dry run

Optimal solution on `[2, 5, 1, 4, 3, 5]` (walk 0 → 2 → 1 → 5 → 5 …):

| phase | slow | fast |
|---|---|---|
| race | 2 | 1 |
| race | 1 | 5 |
| race | 5 | 5 → meet |
| find entrance | slow from 0: 2, 1, 5 | 5, 5, 5 → meet at 5 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(1) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Sorting or marking values negative: both modify the list.
- Starting the walk at index 1 instead of 0 (index 0 is never a target, so it is outside the cycle).
- Returning the meeting point of the race instead of the cycle entrance.

## Similar problems

- Linked List Cycle II
- Missing Number
- First Missing Positive
