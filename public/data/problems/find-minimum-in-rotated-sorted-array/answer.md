## Intuition

A rotated sorted list is two increasing runs, and every value in the left run is bigger than every value in the right run. The minimum is the start of the right run. Comparing a middle value with the **last** value tells which run the middle is in.

## Brute force idea

Scan every value and keep the smallest. O(n).

## Better idea

Scan until the first place where a value is smaller than the one before it: that is the minimum. Still O(n), but it stops early.

## Optimal idea

Binary search: if `nums[mid] > nums[hi]`, the drop is to the right of `mid` (`lo = mid + 1`); otherwise `mid` is in the right run and the minimum is at `mid` or before (`hi = mid`). O(log n).

## Dry run

Optimal solution on `[15, 18, 22, 3, 7, 11]`:

| lo | hi | mid | nums[mid] vs nums[hi] | action |
|---|---|---|---|---|
| 0 | 5 | 2 | 22 > 11 | lo = 3 |
| 3 | 5 | 4 | 7 ≤ 11 | hi = 4 |
| 3 | 4 | 3 | 3 ≤ 7 | hi = 3 → answer 3 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) | O(1) |
| Better | O(n), stops early | O(1) |
| Optimal | O(log n) | O(1) |

## Common pitfalls

- Comparing with `nums[lo]` instead of `nums[hi]`, which breaks on unrotated input.
- Using `hi = mid - 1` when `mid` might be the minimum.
- Assuming duplicates are allowed: this version needs distinct values.

## Similar problems

- Search in Rotated Sorted Array
- Find Minimum in Rotated Sorted Array II
- Find Peak Element
