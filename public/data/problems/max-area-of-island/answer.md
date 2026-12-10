## Intuition

Same flood fill as Number of Islands, but let the fill **count** the cells it covers. Keep the biggest count seen.

## Brute force idea

From **every** land cell, run a fresh BFS with its own visited set to measure the island it belongs to. An island of size k is measured k times: O((m·n)²) in the worst case.

## Better idea

One shared visited set: only start a BFS from land that has not been visited yet, so each island is measured once. O(m·n).

## Optimal idea

DFS that sinks land as it goes and returns `1 + sizes of the four neighbours`. O(m·n) time, no visited set.

## Dry run

Optimal solution on Example 1:

| start | island cells | area | best |
|---|---|---|---|
| (0,1) | (0,1) (0,2) (1,1) | 3 | 3 |
| (1,4) | (1,4) (2,4) (2,3) (3,4) | 4 | 4 |
| (2,0) | (2,0) (3,0) (3,1) | 3 | 4 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O((m * n)^2) | O(m * n) |
| Better | O(m * n) | O(m * n) |
| Optimal | O(m * n) | O(m * n) recursion in the worst case |

## Common pitfalls

- Returning the number of islands instead of the largest area.
- Forgetting to mark a cell before exploring its neighbours, so it is counted twice.
- Returning `None` for an all-water grid instead of 0.

## Similar problems

- Number of Islands
- Making A Large Island
- Count Sub Islands
