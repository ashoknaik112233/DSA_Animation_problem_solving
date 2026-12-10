## Intuition

A square is fixed by the query point and the point **diagonally opposite** it. For a stored point `(px, py)` with `|px - x| == |py - y| > 0`, the other two corners are `(x, py)` and `(px, y)`. Multiply how many times each corner was added.

## Brute force idea

Keep a list of points. For each stored point that could be the diagonal, count the other two corners by scanning the list. O(n²) per count.

## Better idea

Keep a counter of points. For each distinct stored point that is a valid diagonal, multiply the counts of the three corners. O(distinct points) per count.

## Optimal idea

Also group points by x. Only points in the query's column `(x, py)` can be a side; for each, try a square to the left and to the right: O(points in that column) per count.

## Dry run

Optimal solution, query (3, 3) after the second (3, 1):

| column point | side | right square corners | left square corners | ways |
|---|---|---|---|---|
| (3, 1) ×2 | 2 | (5,3), (5,1): none | (1,3) ×1, (1,1) ×1 | 2 × 1 × 1 = 2 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) per count | O(n) |
| Better | O(distinct points) per count | O(n) |
| Optimal | O(points in the query's column) per count | O(n) |

## Common pitfalls

- Counting the query point itself as a corner (side length 0).
- Ignoring duplicates, which multiply the number of squares.
- Only checking squares on one side of the column.

## Similar problems

- Count Number of Rectangles Containing Each Point
- Minimum Area Rectangle
- Valid Square
