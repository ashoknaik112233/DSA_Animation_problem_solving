## Intuition

The spiral peels the matrix ring by ring: the top row left to right, the right column downwards, the bottom row right to left, the left column upwards. Then the same again on the inner rectangle.

## Brute force idea

Take the first row, then rotate the rest of the matrix anticlockwise so the next side becomes the first row, and repeat. Each rotation copies the remaining matrix: O(m·n·min(m, n)).

## Better idea

Walk cell by cell with a direction, turning right whenever the next cell is outside the grid or already visited. O(m·n) time with an O(m·n) visited set.

## Optimal idea

Keep four boundaries `top`, `bottom`, `left`, `right`. Walk each side and move its boundary inward. O(m·n) time, O(1) extra memory.

## Dry run

Optimal solution on `[[3,1,4],[1,5,9]]`:

| side | cells | boundary after |
|---|---|---|
| top row → | 3 1 4 | top = 1 |
| right column ↓ | 9 | right = 1 |
| bottom row ← | 5 1 | bottom = 0 |
| left column ↑ | – (top > bottom) | stop |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(m * n * min(m, n)) | O(m * n) |
| Better | O(m * n) | O(m * n) |
| Optimal | O(m * n) | O(1) extra |

## Common pitfalls

- Visiting the middle row or column twice in non-square grids (check the boundaries before the bottom and left sides).
- Turning left instead of right.
- Off-by-one errors when shrinking the boundaries.

## Similar problems

- Spiral Matrix II
- Rotate Image
- Spiral Matrix III
