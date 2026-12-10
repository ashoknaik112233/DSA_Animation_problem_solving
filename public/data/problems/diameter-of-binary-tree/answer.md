## Intuition

Every path has one **highest** node. Through that node, the longest path goes down its left side as far as possible and down its right side as far as possible: `height(left) + height(right)` edges.

## Brute force idea

For every node, compute the heights of both subtrees from scratch and update the best sum. Heights are recomputed many times: O(n²) on a skewed tree.

## Better idea

Same idea but store each node's height in a dictionary the first time it is computed. O(n) time, O(n) extra space.

## Optimal idea

One post-order DFS that returns the height of each subtree and, on the way, updates `best = max(best, left + right)`. O(n) time, O(h) stack.

## Dry run

Optimal solution on `[1, 2, 3, 4, 5]`:

| node | left h | right h | best |
|---|---|---|---|
| 4 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 |
| 2 | 1 | 1 | 2 |
| 3 | 0 | 0 | 2 |
| 1 | 2 | 1 | 3 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(h) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(h) |

## Common pitfalls

- Returning the diameter through the root only.
- Mixing up nodes and edges (the answer counts edges).
- Returning `best` from the helper instead of the height.

## Similar problems

- Binary Tree Maximum Path Sum
- Longest Univalue Path
- Maximum Depth of Binary Tree
