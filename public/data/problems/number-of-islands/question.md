A satellite photo of the sea is turned into a grid: `"1"` is land and `"0"` is water. Land cells that touch **up, down, left or right** belong to the same island.

Given the `grid`, return how many islands it shows.

### Examples

**Example 1**
Input: `grid = [["1","1","0","0","1"],["1","0","0","1","1"],["0","0","1","0","0"],["0","1","1","0","1"]]`
Output: `4`

**Example 2**
Input: `grid = [["0","0"],["0","0"]]`
Output: `0`

**Example 3**
Input: `grid = [["1","1","1"],["0","1","0"],["1","1","1"]]`
Output: `1`

### Constraints

- The grid is at most 300 × 300; every cell is `"0"` or `"1"`.
