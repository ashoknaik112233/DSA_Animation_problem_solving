## Intuition

Split a rotated list anywhere and **at least one half is perfectly sorted**. For the sorted half we can tell immediately whether the target lies inside its range; if not, it must be in the other half.

## Brute force idea

Scan every index. O(n).

## Better idea

First binary-search the index of the minimum (the rotation point). That splits the list into two sorted parts; binary-search the one whose range contains the target. Two searches: O(log n).

## Optimal idea

One binary search: at each step decide which half is sorted (`nums[lo] <= nums[mid]` means the left half is), check whether the target falls in its range, and discard the other half. O(log n) in a single pass.

## Dry run

Optimal solution on `[10, 13, 17, 1, 4, 7]`, `target = 4`:

| lo | hi | mid | sorted half | target inside? | action |
|---|---|---|---|---|---|
| 0 | 5 | 2 | left [10..17] | no | lo = 3 |
| 3 | 5 | 4 | value 4 = target | – | found 4 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) | O(1) |
| Better | O(log n), two binary searches | O(1) |
| Optimal | O(log n) | O(1) |

## Common pitfalls

- Using `<` instead of `<=` in `nums[lo] <= nums[mid]`, which fails when `lo == mid`.
- Checking only one bound of the sorted half's range.
- Returning the value instead of its index.

## Similar problems

- Find Minimum in Rotated Sorted Array
- Search in Rotated Sorted Array II
- Binary Search
