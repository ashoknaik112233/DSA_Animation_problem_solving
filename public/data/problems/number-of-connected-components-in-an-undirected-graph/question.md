A town has `n` houses (numbered `0` to `n - 1`) and some two-way footpaths given as `edges`. Houses that can reach each other by footpath form one neighbourhood.

Return the number of neighbourhoods (connected components).

### Examples

**Example 1**
Input: `n = 5`, `edges = [[0,1],[1,2],[3,4]]`
Output: `2`

**Example 2**
Input: `n = 4`, `edges = []`
Output: `4`

**Example 3**
Input: `n = 4`, `edges = [[0,1],[1,2],[2,3]]`
Output: `1`

### Constraints

- `1 ≤ n ≤ 2000`; edges are distinct and have no self-loops.
