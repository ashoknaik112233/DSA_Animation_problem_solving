## Intuition

Water above column `i` rises to the **lower** of the tallest pillar on its left and the tallest on its right: `water[i] = min(maxLeft, maxRight) - height[i]` (never below 0). The whole problem is getting those two maxima cheaply.

## Brute force idea

For every column, scan left for the tallest pillar and scan right for the tallest pillar. O(n²) time, O(1) space.

## Better idea

Precompute `left_max[i]` with one pass from the left and `right_max[i]` with one pass from the right, then add up `min(left_max[i], right_max[i]) - height[i]`. O(n) time, O(n) space.

## Optimal idea

Two pointers `l` and `r` with running maxima. Whichever side has the **smaller** running max is the limiting side: its water is already decided, so add it and move that pointer inward. O(n) time, O(1) space.

## Dry run

Optimal solution on `[3, 0, 2, 0, 4, 1, 2]`:

| l | r | left_max | right_max | action | water |
|---|---|---|---|---|---|
| 0 | 6 | 3 | 2 | right smaller: r=6 adds 0 | 0 |
| 0 | 5 | 3 | 2 | r=5 adds 1 | 1 |
| 0 | 4 | 3 | 4 | left smaller: l=0 adds 0 | 1 |
| 1 | 4 | 3 | 4 | l=1 adds 3 | 4 |
| 2 | 4 | 3 | 4 | l=2 adds 1 | 5 |
| 3 | 4 | 3 | 4 | l=3 adds 3 | 8 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(1) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Using `max` instead of `min` of the two walls.
- Letting a column add negative water when it is taller than both sides.
- In the two-pointer version, moving the side with the larger max.

## Similar problems

- Container With Most Water
- Trapping Rain Water II
- Product of Array Except Self
