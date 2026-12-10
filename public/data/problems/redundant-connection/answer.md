## Intuition

Add the cables one by one. The first cable whose two ends are **already connected** closes the loop. Because the loop's other cables all came earlier, this is also the last cable of the loop in the list.

## Brute force idea

Try removing each edge, starting from the last, and check whether the remaining `n - 1` edges form a connected graph (a tree). O(n²).

## Better idea

Build the graph edge by edge; before adding `[u, v]`, run a DFS to see if `v` is already reachable from `u`. O(n²) in the worst case.

## Optimal idea

Union-find with path compression and union by size: `find(u) == find(v)` means the edge is redundant. O(n·α(n)), practically linear.

## Dry run

Optimal solution on Example 1:

| edge | find(u) | find(v) | action |
|---|---|---|---|
| 1-2 | 1 | 2 | union |
| 2-3 | 1 | 3 | union |
| 3-4 | 1 | 4 | union |
| 1-4 | 1 | 1 | same set → answer |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(n) |
| Better | O(n^2) | O(n) |
| Optimal | O(n * alpha(n)) | O(n) |

## Common pitfalls

- Returning the first edge of the loop instead of the one that closes it.
- Forgetting that nodes are numbered from 1.
- Skipping path compression, which can make finds slow.

## Similar problems

- Redundant Connection II
- Graph Valid Tree
- Number of Connected Components in an Undirected Graph
