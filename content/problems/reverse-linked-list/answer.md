## Intuition

Reversing means every `next` arrow must point the other way. Walking forward, we can flip one arrow at a time as long as we remember where the rest of the list continues.

## Brute force idea

Read the values into an array, then build a **new** list from the array backwards. O(n) time but O(n) extra nodes.

## Better idea

Recursively reverse everything after the head, then hook the head on at the end: `head.next.next = head`. O(n) time, O(n) call stack.

## Optimal idea

Keep `prev`, `cur` and `nxt`: save `cur.next`, point `cur.next` at `prev`, move both forward. O(n) time, O(1) space.

## Dry run

Optimal solution on `[4, 8, 15]`:

| step | prev | cur | list so far |
|---|---|---|---|
| start | None | 4 | – |
| 1 | 4 | 8 | 4 |
| 2 | 8 | 15 | 8 → 4 |
| 3 | 15 | None | 15 → 8 → 4 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) | O(n) new nodes |
| Better | O(n) | O(n) call stack |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Losing the rest of the list by overwriting `cur.next` before saving it.
- Returning `cur` (None at the end) instead of `prev`.
- In the recursive version, forgetting `head.next = None`, which creates a cycle.

## Similar problems

- Reverse Linked List II
- Reverse Nodes in k-Group
- Palindrome Linked List
