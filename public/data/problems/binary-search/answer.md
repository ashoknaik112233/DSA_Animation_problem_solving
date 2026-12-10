## Intuition

Because the list is sorted, one comparison with the middle element tells us which **half** can still contain the target. Throwing away half of the remaining range every step needs only about log₂ n steps.

## Brute force idea

Scan from left to right until we meet the target (or pass the end). O(n) time – it ignores the fact that the list is sorted.

## Better idea

Binary search written **recursively**: look at the middle of `[lo, hi]`, then call the function again on the left or right half. O(log n) time, but every call adds a frame to the call stack, so it uses O(log n) extra space.

## Optimal idea

The same halving with a **loop** that moves `lo` and `hi` directly: O(log n) time and O(1) space, and no recursion limits to worry about.

## Dry run

Optimal solution on `nums = [-7, -2, 0, 4, 9, 15, 21, 30]`, `target = 21`:

| lo | hi | mid | nums[mid] | action |
|---|---|---|---|---|
| 0 | 7 | 3 | 4 | 4 < 21 → lo = 4 |
| 4 | 7 | 5 | 15 | 15 < 21 → lo = 6 |
| 6 | 7 | 6 | 21 | found → return 6 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) | O(1) |
| Better | O(log n) | O(log n) call stack |
| Optimal | O(log n) | O(1) |

## Common pitfalls

- Loop condition `lo < hi` instead of `lo <= hi` misses a one-element range.
- Updating `lo = mid` or `hi = mid` instead of `mid ± 1` can loop forever.
- In languages with fixed-size integers, `(lo + hi) / 2` can overflow; `lo + (hi - lo) // 2` cannot.

## Similar problems

- Search Insert Position
- First Bad Version
- Search in Rotated Sorted Array
- Find First and Last Position of Element in Sorted Array
