## Intuition

Mirroring a tree is the same as mirroring each subtree and then swapping the two subtrees. Every node is handled the same way, so the work is a simple traversal that swaps `left` and `right`.

## Brute force idea

Build a brand-new tree where each new node's left child is the mirror of the old right subtree and vice versa. O(n) time, but O(n) new nodes.

## Better idea

Visit nodes level by level with a queue and swap the children of each node in place. O(n) time, O(width) queue.

## Optimal idea

Recursively swap the children of the root, then invert both subtrees. O(n) time, O(height) call stack, no extra nodes.

## Dry run

Optimal solution on `[5, 3, 8, 1, 4, 7, 9]`:

| node | children before | children after |
|---|---|---|
| 5 | 3, 8 | 8, 3 |
| 8 | 7, 9 | 9, 7 |
| 3 | 1, 4 | 4, 1 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) | O(n) new nodes |
| Better | O(n) | O(w), w = widest level |
| Optimal | O(n) | O(h) call stack |

## Common pitfalls

- Assigning `root.left = invert(root.right)` and then using the already-overwritten `root.left`.
- Forgetting the empty tree.
- Mirroring only the top level.

## Similar problems

- Symmetric Tree
- Same Tree
- Flip Equivalent Binary Trees
