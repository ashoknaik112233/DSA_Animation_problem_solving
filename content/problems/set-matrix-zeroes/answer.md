## Intuition

First **find** every original zero, then **wipe**. Mixing the two steps lets new zeroes spread. All you need to remember is which rows and which columns must be wiped.

## Brute force idea

Copy the matrix, scan the copy for zeroes, and wipe rows and columns in the original. O(m·n·(m + n)) time and O(m·n) memory.

## Better idea

Record the zero rows and zero columns in two sets, then set every cell in one of them to 0. O(m·n) time, O(m + n) memory.

## Optimal idea

Use the first row and first column as the marker sets, plus one flag for whether the first column itself had a zero. Clear the inner cells from the markers, then the first row and column last. O(m·n) time, O(1) memory.

## Dry run

Better solution on Example 1:

| step | rows | columns |
|---|---|---|
| scan | {0, 2} | {2, 0} |
| wipe | rows 0 and 2 zero | columns 0 and 2 zero |

Only `5` at (1,1) survives.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(m * n * (m + n)) | O(m * n) |
| Better | O(m * n) | O(m + n) |
| Optimal | O(m * n) | O(1) |

## Common pitfalls

- Wiping while scanning, so new zeroes spread.
- Clearing the marker row/column before using it.
- Forgetting the separate flag for the first column (or row).

## Similar problems

- Game of Life
- Rotate Image
- Spiral Matrix
