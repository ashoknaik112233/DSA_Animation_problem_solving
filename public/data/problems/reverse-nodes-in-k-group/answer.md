## Intuition

Handle the list one block of `k` nodes at a time: check that a full block exists, reverse its links, and connect the node **before** the block to the block's new first node, and the block's new last node to whatever follows.

## Brute force idea

Copy the values into an array, reverse every full chunk of `k` in the array, and build a new list. O(n) time, O(n) space.

## Better idea

Recursively: reverse the first `k` nodes, then let the old first node (now last) point to the result of the recursive call on the rest. O(n) time, O(n/k) call stack.

## Optimal idea

Iteratively with a dummy node and a `group_prev` pointer: find the k-th node, reverse the block in place, reconnect, and move `group_prev` to the block's new tail. O(n) time, O(1) space.

## Dry run

Optimal solution on `[1, 2, 3, 4, 5, 6, 7]`, `k = 3`:

| block | before | after |
|---|---|---|
| 1 | 1 2 3 | 3 2 1 |
| 2 | 4 5 6 | 6 5 4 |
| 3 | 7 (short) | unchanged |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) | O(n) |
| Better | O(n) | O(n / k) call stack |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Reversing a final block that has fewer than `k` nodes.
- Losing the link from the previous block to the new block head.
- Moving `group_prev` to the wrong node (it should be the old block head).

## Similar problems

- Reverse Linked List
- Swap Nodes in Pairs
- Reverse Linked List II
