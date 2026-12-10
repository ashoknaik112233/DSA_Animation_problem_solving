## Intuition

Checking a node only against its direct children is not enough: a value deep in the left subtree must also be smaller than **every ancestor** it hangs to the left of. So every node has a range `(low, high)` it must fall into.

## Brute force idea

For every node, check that every value in its left subtree is smaller and every value in its right subtree is larger. O(n²) on a skewed tree.

## Better idea

An in-order traversal of a valid BST visits values in strictly increasing order. Collect them in a list and check it is strictly increasing. O(n) time, O(n) space.

## Optimal idea

DFS with bounds: the root may be anything; going left narrows `high` to the node's value, going right narrows `low`. O(n) time, O(h) stack, no list.

## Dry run

Optimal solution on `[5, 2, 8, 1, 6]`:

| node | allowed range | ok? |
|---|---|---|
| 5 | (-∞, ∞) | yes |
| 2 | (-∞, 5) | yes |
| 1 | (-∞, 2) | yes |
| 6 | (2, 5) | **no** → `False` |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(h) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(h) |

## Common pitfalls

- Only comparing a node with its children.
- Allowing equal values.
- Using a sentinel like `-2³¹` that can collide with real values; use infinity or `None`.

## Similar problems

- Binary Tree Inorder Traversal
- Kth Smallest Element in a BST
- Recover Binary Search Tree
