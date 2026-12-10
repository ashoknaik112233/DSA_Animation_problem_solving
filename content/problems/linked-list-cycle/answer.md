## Intuition

Without a cycle, walking `next` eventually reaches `None`. With a cycle we come back to a node we have seen. Either remember the nodes, or race two walkers: the faster one must lap the slower one inside a cycle.

## Brute force idea

Keep a **list** of visited nodes and, at each step, scan it for the current node. O(n²) time, O(n) space.

## Better idea

Keep a **set** of visited nodes: O(1) check per step. O(n) time, O(n) space.

## Optimal idea

Floyd's tortoise and hare: `slow` moves one step, `fast` two. If `fast` reaches the end there is no cycle; if they meet, there is one. O(n) time, O(1) space.

## Dry run

Optimal solution on `[3, 2, 0, -4]` with the tail linked to index 1:

| step | slow | fast |
|---|---|---|
| 0 | 3 | 3 |
| 1 | 2 | 0 |
| 2 | 0 | 2 |
| 3 | -4 | -4 → meet → `True` |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(n) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Comparing values instead of node identity (values can repeat).
- Not checking `fast.next` before jumping two steps.
- Starting `fast` one step ahead and then checking equality before moving.

## Similar problems

- Linked List Cycle II
- Find the Duplicate Number
- Happy Number
