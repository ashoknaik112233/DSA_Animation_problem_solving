## Intuition

Sorted order means a sum that is too small can only grow by moving the **left** end right, and a sum that is too big can only shrink by moving the **right** end left. Each comparison rules out one value for good.

## Brute force idea

Try every pair `(i, j)`: O(n²) time, O(1) space. It ignores the sorting completely.

## Better idea

For each `i`, binary-search the rest of the list for `target - numbers[i]`. O(n log n) time, O(1) space.

## Optimal idea

Start `left` at the first value and `right` at the last. If the sum is too small, move `left` right; if it is too big, move `right` left; if it matches, return. O(n) time, O(1) space.

## Dry run

Optimal solution on `[1, 3, 4, 6, 8, 11, 15]`, `target = 14`:

| left | right | sum | action |
|---|---|---|---|
| 0 (1) | 6 (15) | 16 | too big → right-- |
| 0 (1) | 5 (11) | 12 | too small → left++ |
| 1 (3) | 5 (11) | 14 | found → `[2, 6]` |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(1) |
| Better | O(n log n) | O(1) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Returning 0-based indices: the answer is 1-based.
- Using a hash map: it works but needs O(n) space, which the problem forbids.
- Moving both pointers at once and skipping the answer.

## Similar problems

- Two Sum
- 3Sum
- Two Sum IV – Input Is a BST
