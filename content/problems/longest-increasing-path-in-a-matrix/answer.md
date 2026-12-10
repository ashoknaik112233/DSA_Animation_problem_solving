## Intuition

Because each step goes strictly uphill, a path can never loop. So the longest path **starting** at a cell is fixed: `1 + max(longest from each higher neighbour)`. It can be computed once per cell.

## Brute force idea

DFS from every cell exploring every increasing path, without remembering anything. Exponential in the worst case.

## Better idea

The same DFS with a memo of the longest path from each cell: O(m·n).

## Optimal idea

Topological layers: count each cell's higher neighbours, start with the cells that have none (peaks), and peel layer after layer, like Kahn's algorithm. The number of layers is the answer. O(m·n), no recursion.

## Dry run

Optimal solution on Example 3, `[[3,1],[3,4]]`:

| layer | cells removed | why |
|---|---|---|
| 1 | 3 at (0,0), 4 at (1,1) | no higher neighbour |
| 2 | 1 at (0,1), 3 at (1,0) | their higher neighbours are gone |

Two layers, so the answer is 2.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | exponential in the worst case | O(m * n) |
| Better | O(m * n) | O(m * n) |
| Optimal | O(m * n) | O(m * n) |

## Common pitfalls

- Using a visited set, which is unnecessary (paths can't loop) and breaks memoisation.
- Allowing equal heights.
- Recursion depth on large grids in Python (the layer method avoids it).

## Similar problems

- Longest Increasing Subsequence
- Number of Increasing Paths in a Grid
- Course Schedule II
