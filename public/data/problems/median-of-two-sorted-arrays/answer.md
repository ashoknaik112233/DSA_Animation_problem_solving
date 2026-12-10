## Intuition

The median splits all values into a **left half** and a **right half** of equal size where everything on the left is ≤ everything on the right. If we take `i` values from `a` for the left half, the number taken from `b` is forced. So we only have to search for the right `i`.

## Brute force idea

Concatenate, sort, and read the middle. O((m + n) log(m + n)).

## Better idea

Merge the two sorted lists with two pointers, stopping at the middle. O(m + n) time, O(1) extra space.

## Optimal idea

Binary-search `i` in the shorter list. With `j = half - i`, the split is correct when `a[i-1] ≤ b[j]` and `b[j-1] ≤ a[i]`. If `a[i-1]` is too big, take fewer from `a`; otherwise take more. O(log min(m, n)).

## Dry run

Optimal solution on `a = [1, 4, 9]`, `b = [2, 6]` (search over the shorter list `b`, half = 3):

| lo | hi | i (from b) | j (from a) | check | action |
|---|---|---|---|---|---|
| 0 | 2 | 1 | 2 | b[0]=2 ≤ a[2]=9, a[1]=4 ≤ b[1]=6 | valid |

Left half `{2, 1, 4}`, total odd → median = max(left) = 4.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O((m + n) log(m + n)) | O(m + n) |
| Better | O(m + n) | O(1) |
| Optimal | O(log min(m, n)) | O(1) |

## Common pitfalls

- Binary-searching the longer list, which can push `j` out of range.
- Forgetting the ±infinity sentinels when a side is empty.
- Integer division for the even-length average.

## Similar problems

- Kth Smallest Element in a Sorted Matrix
- Find K-th Smallest Pair Distance
- Merge Sorted Array
