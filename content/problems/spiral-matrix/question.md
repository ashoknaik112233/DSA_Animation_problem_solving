A snail crawls around a garden grid, starting at the top-left, going **right**, then down, then left, then up, turning inward each time it hits the edge or a cell it has already visited.

Return the values of `matrix` in the order the snail visits them.

### Examples

**Example 1**
Input: `matrix = [[3,1,4],[1,5,9]]`
Output: `[3,1,4,9,5,1]`

**Example 2**
Input: `matrix = [[7],[8],[9]]`
Output: `[7,8,9]`

**Example 3**
Input: `matrix = [[1,2,3],[8,9,4],[7,6,5]]`
Output: `[1,2,3,4,5,6,7,8,9]`

### Constraints

- The grid is at most 10 × 10.
