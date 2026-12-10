## Intuition

The best rectangle is limited by its **shortest** bar. For each bar, the widest rectangle with exactly that height stretches left and right until it meets a shorter bar. A stack of increasing heights tells us both of those boundaries.

## Brute force idea

For every pair `(i, j)` take `min(heights[i..j]) * (j - i + 1)`. O(n³).

## Better idea

Fix the left edge `i` and extend `j` to the right while keeping a running minimum. O(n²).

## Optimal idea

Walk the bars with a stack of indices whose heights increase. When a shorter bar arrives, every taller bar on the stack has found its right boundary; its left boundary is the index below it on the stack. Pop, compute the area, continue. A sentinel bar of height 0 at the end flushes the stack. O(n).

## Dry run

Optimal solution on `[3, 1, 4, 5, 2, 2]` (+ sentinel 0):

| i | h | popped → area | stack after |
|---|---|---|---|
| 0 | 3 | – | 0 |
| 1 | 1 | 3 → 3·1 = 3 | 1 |
| 2 | 4 | – | 1 2 |
| 3 | 5 | – | 1 2 3 |
| 4 | 2 | 5 → 5, 4 → 8 | 1 4 |
| 5 | 2 | – | 1 4 5 |
| 6 | 0 | 2 → 2, 2 → 8, 1 → 6 | 6 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^3) | O(1) |
| Better | O(n^2) | O(1) |
| Optimal | O(n) | O(n) |

## Common pitfalls

- Forgetting the sentinel, which leaves bars on the stack at the end.
- Computing the width as `i - top` instead of `i - new_top - 1`.
- Using values instead of indices on the stack.

## Similar problems

- Maximal Rectangle
- Daily Temperatures
- Trapping Rain Water
