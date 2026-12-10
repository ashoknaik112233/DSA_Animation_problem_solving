## Intuition

The visible node on each level is simply the **last** node of that level from left to right. A deeper node hiding on the left is visible if nothing on the right reaches that depth.

## Brute force idea

For each depth `d`, walk the whole tree collecting the nodes at depth `d`, and keep the last one. O(n·h).

## Better idea

Do a level-order traversal that builds every level as a list, then take the last value of each list. O(n) time, O(n) space for the lists.

## Optimal idea

DFS that visits the **right** child first, carrying the depth. The first node met at each new depth is the visible one. O(n) time, O(h) space plus one value per level.

## Dry run

Optimal solution on `[1, 2, 3, 4]` (right child first):

| visit | depth | new depth? | view |
|---|---|---|---|
| 1 | 0 | yes | [1] |
| 3 | 1 | yes | [1, 3] |
| 2 | 1 | no | [1, 3] |
| 4 | 2 | yes | [1, 3, 4] |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * h) | O(h) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(h) |

## Common pitfalls

- Only following right children and missing left nodes on deeper levels.
- Visiting left first in the DFS version.
- Returning the first node of each level instead of the last.

## Similar problems

- Binary Tree Level Order Traversal
- Populating Next Right Pointers in Each Node
- Boundary of Binary Tree
