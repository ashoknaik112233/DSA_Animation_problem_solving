An island is a grid of heights. The **Pacific** touches the top and left edges and the **Atlantic** touches the bottom and right edges. Rain on a cell flows to any neighbour (up, down, left, right) whose height is **less than or equal** to it, and from edge cells into the bordering ocean.

Return the coordinates `[r, c]` of every cell from which rain can reach **both** oceans, in any order.

### Examples

**Example 1**
Input: `heights = [[1,2,3],[8,9,4],[7,6,5]]`
Output: `[[0,2],[1,0],[1,1],[1,2],[2,0],[2,1],[2,2]]`
Why: the 1 and the 2 in the top-left corner are lower than all their other neighbours, so their water never reaches the Atlantic. The 6 at (2,1) reaches the Pacific along 6 → 5 → 4 → 3.

**Example 2**
Input: `heights = [[1]]`
Output: `[[0,0]]`

**Example 3**
Input: `heights = [[2,1],[1,2]]`
Output: `[[0,0],[0,1],[1,0],[1,1]]`

### Constraints

- The grid is at most 200 × 200; heights are between 0 and 100 000.
