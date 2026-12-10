## Intuition

Starting at the root: if both values are smaller, the answer is in the left subtree; if both are larger, it is in the right subtree. The first node where they **split** (or one equals the node) is the lowest common ancestor.

## Brute force idea

Ignore the BST order: find the root-to-node path for `p` and for `q` with a full DFS, and return the last node the two paths share. O(n) time and space.

## Better idea

Use the BST order recursively: go left if both values are smaller, right if both are larger, else return the current node. O(h) time, O(h) stack.

## Optimal idea

The same decisions in a `while` loop. O(h) time, O(1) space.

## Dry run

Optimal solution on Example 1 with `p = 4`, `q = 7`:

| node | compare | move |
|---|---|---|
| 8 | both smaller | left |
| 3 | both larger | right |
| 6 | 4 < 6 < 7 | split → answer 6 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) | O(n) |
| Better | O(h) | O(h) call stack |
| Optimal | O(h) | O(1) |

## Common pitfalls

- Using `<=` comparisons and walking past a node that equals `p` or `q`.
- Solving the general binary-tree version and ignoring the BST order.
- Returning the node instead of its value (or the other way around).

## Similar problems

- Lowest Common Ancestor of a Binary Tree
- Lowest Common Ancestor of Deepest Leaves
- Search in a Binary Search Tree
