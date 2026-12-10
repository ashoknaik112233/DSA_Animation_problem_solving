## Intuition

A graph on `n` nodes is a tree exactly when it is **connected** and has **n - 1 edges** (equivalently: connected and no cycle). Any check that confirms two of these properties is enough.

## Brute force idea

For every edge, remove it and check whether its two ends are still connected; if they are, the edge is on a cycle. Then check that one search reaches every node. O(E·(V + E)).

## Better idea

One DFS from node 0 that remembers each node's parent: reaching an already-visited node that is not the parent means a cycle. At the end, every node must be visited. O(V + E).

## Optimal idea

Reject at once unless `len(edges) == n - 1`. Then union-find: if any edge joins two nodes already in the same set, there is a cycle. With n - 1 edges and no cycle, the graph is connected. O(E·α(V)).

## Dry run

Optimal solution on Example 2:

| edge | same set? | result |
|---|---|---|
| count | 5 edges, need 4 | `False` at once |

On Example 1 (4 edges): 0-1, 0-2, 0-3, 1-4 are all merges, so the answer is `True`.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(E * (V + E)) | O(V + E) |
| Better | O(V + E) | O(V + E) |
| Optimal | O(E * alpha(V)) | O(V) |

## Common pitfalls

- Checking only for cycles and forgetting connectivity (or the other way round).
- Treating the parent edge as a cycle in an undirected DFS.
- Forgetting `n = 1` with no edges is a valid tree.

## Similar problems

- Redundant Connection
- Number of Connected Components in an Undirected Graph
- Course Schedule
