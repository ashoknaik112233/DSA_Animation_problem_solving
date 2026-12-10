## Intuition

A tree is balanced if both subtrees are balanced **and** their heights differ by at most one. Heights are computed bottom-up anyway, so we can check balance while computing them.

## Brute force idea

At every node compute both subtree heights from scratch, compare, then recurse into both children. O(n²) on a skewed tree.

## Better idea

Same top-down checks, but heights are cached in a dictionary so each is computed once. O(n) time, O(n) space.

## Optimal idea

One post-order DFS returning the height, or `-1` as soon as any subtree is unbalanced; `-1` propagates straight up. O(n) time, O(h) stack, stops early.

## Dry run

Optimal solution on `[1, 2, 3, 4, None, None, None, 5]`:

| node | left | right | returns |
|---|---|---|---|
| 5 | 0 | 0 | 1 |
| 4 | 1 | 0 | 2 |
| 2 | 2 | 0 | -1 (unbalanced) |
| 1 | -1 | – | -1 → `False` |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(h) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(h) |

## Common pitfalls

- Only checking the root's two subtrees.
- Comparing depths of the shallowest and deepest leaves instead of subtree heights.
- Forgetting to propagate `-1` upward.

## Similar problems

- Maximum Depth of Binary Tree
- Diameter of Binary Tree
- Balance a Binary Search Tree
