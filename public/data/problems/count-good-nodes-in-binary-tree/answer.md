## Intuition

A node is good when its value is at least the **maximum** of the path above it. So instead of remembering the whole path, we only need its running maximum.

## Brute force idea

Carry the whole path as a list; at each node compare its value with every value in the path. O(n·h) time and copied paths.

## Better idea

Breadth-first search where each queue entry carries `(node, max_so_far)`. O(n) time, O(width) space.

## Optimal idea

DFS with `max_so_far` as a parameter: count the node if `node.val >= max_so_far`, then recurse with `max(max_so_far, node.val)`. O(n) time, O(h) stack.

## Dry run

Optimal solution on `[3, 1, 4, 3, None, 1, 5]`:

| node | max above | good? | count |
|---|---|---|---|
| 3 | -∞ | yes | 1 |
| 1 | 3 | no | 1 |
| 3 | 3 | yes | 2 |
| 4 | 3 | yes | 3 |
| 1 | 4 | no | 3 |
| 5 | 4 | yes | 4 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * h) | O(n * h) for copied paths |
| Better | O(n) | O(w) |
| Optimal | O(n) | O(h) |

## Common pitfalls

- Using `>` instead of `>=`: equal values are good.
- Updating a shared maximum that leaks between branches.
- Forgetting that the root is always good.

## Similar problems

- Path Sum
- Maximum Difference Between Node and Ancestor
- Sum of Root To Leaf Binary Numbers
