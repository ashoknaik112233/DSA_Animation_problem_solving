## Intuition

Start with every house in its own group. Each footpath that joins two **different** groups merges them, reducing the count by one. What is left at the end is the number of components.

## Brute force idea

Label each node with its own number, then keep sweeping the edges, giving both ends the smaller label, until nothing changes. Count distinct labels. O(V·E) in the worst case.

## Better idea

Build an adjacency list and run a DFS from every node that has not been visited yet; each new start is a new component. O(V + E).

## Optimal idea

Union-find: start with `n` components and decrement whenever `union(u, v)` actually merges two sets. O(E·α(V)) and no adjacency list.

## Dry run

Optimal solution on Example 1:

| edge | merged? | components |
|---|---|---|
| start | – | 5 |
| 0-1 | yes | 4 |
| 1-2 | yes | 3 |
| 3-4 | yes | 2 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(V * E) | O(V) |
| Better | O(V + E) | O(V + E) |
| Optimal | O(E * alpha(V)) | O(V) |

## Common pitfalls

- Forgetting isolated nodes that appear in no edge.
- Decrementing the count even when both ends are already in the same set.
- Treating edges as directed.

## Similar problems

- Number of Islands
- Graph Valid Tree
- Number of Provinces
