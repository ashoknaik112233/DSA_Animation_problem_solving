In a spreadsheet, any cell that is `0` should wipe out its **whole row and column**: set them all to `0`. Do it in place on `matrix` and return it. Zeroes created by the wiping don't spread further.

### Examples

**Example 1**
Input: `matrix = [[1,2,0],[4,5,6],[0,8,9]]`
Output: `[[0,0,0],[0,5,0],[0,0,0]]`

**Example 2**
Input: `matrix = [[1,0]]`
Output: `[[0,0]]`

**Example 3**
Input: `matrix = [[3,4],[5,6]]`
Output: `[[3,4],[5,6]]`

### Constraints

- The grid is at most 200 × 200.
