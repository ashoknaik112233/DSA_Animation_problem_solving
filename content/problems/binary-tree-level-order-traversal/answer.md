## Intuition

A queue releases nodes in the order they arrived. If we enqueue children as we visit parents, nodes come out level by level; we just need to know where each level ends (the queue length at the start of the level).

## Brute force idea

Find the height `h`, then for each depth `d` run a full DFS that collects only nodes at depth `d`. O(n·h).

## Better idea

One DFS that carries the depth and appends each value to `levels[depth]`. O(n) time, O(h) stack.

## Optimal idea

Breadth-first search with a queue: for each level, pop exactly `len(queue)` nodes and push their children. O(n) time, O(width) queue, no recursion.

## Dry run

Optimal solution on `[7, 3, 11, None, 5, 9]`:

| level | queue at start | values |
|---|---|---|
| 0 | 7 | [7] |
| 1 | 3, 11 | [3, 11] |
| 2 | 5, 9 | [5, 9] |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * h) | O(h) |
| Better | O(n) | O(h) |
| Optimal | O(n) | O(w) |

## Common pitfalls

- Reading `len(queue)` inside the loop instead of once per level.
- Visiting the right child before the left one.
- Returning `[[]]` for an empty tree.

## Similar problems

- Binary Tree Zigzag Level Order Traversal
- Binary Tree Right Side View
- Average of Levels in Binary Tree
