## Intuition

The depth of a tree is one (for the root) plus the larger depth of its two subtrees. An empty tree has depth 0.

## Brute force idea

Collect every root-to-leaf path as a list and return the longest length. O(n·h) time and space for the copied paths.

## Better idea

Breadth-first search: process the tree one level at a time and count levels. O(n) time, O(width) space.

## Optimal idea

`depth(node) = 1 + max(depth(left), depth(right))`. O(n) time, O(height) call stack.

## Dry run

Optimal solution on `[6, 2, 9, None, None, 7, 12, None, 8]`:

| node | depth(left) | depth(right) | result |
|---|---|---|---|
| 8 | 0 | 0 | 1 |
| 7 | 0 | 1 | 2 |
| 12 | 0 | 0 | 1 |
| 9 | 2 | 1 | 3 |
| 2 | 0 | 0 | 1 |
| 6 | 1 | 3 | 4 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * h) | O(n * h) for the copied paths |
| Better | O(n) | O(w) |
| Optimal | O(n) | O(h) call stack |

## Common pitfalls

- Counting edges instead of nodes.
- Returning 1 for an empty tree.
- Only following the left child.

## Similar problems

- Minimum Depth of Binary Tree
- Balanced Binary Tree
- Diameter of Binary Tree
