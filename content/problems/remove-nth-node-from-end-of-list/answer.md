## Intuition

If one pointer starts `n` nodes ahead of another and both move together, then when the front pointer hits the end, the back pointer is exactly in front of the node to remove.

## Brute force idea

Copy all values into an array, delete index `len - n`, and build a new list. O(n) time, O(n) space.

## Better idea

Two passes: count the length `L`, then walk `L - n` steps from a dummy node and unlink the next node. O(n) time, O(1) space.

## Optimal idea

One pass: move `fast` `n + 1` steps from a dummy, then move `fast` and `slow` together until `fast` is None; `slow.next` is the node to remove. O(n) time, O(1) space.

## Dry run

Optimal solution on `[3, 6, 9, 12, 15]`, `n = 2`:

| step | slow | fast |
|---|---|---|
| fast moves 3 ahead | dummy | 9 |
| together | 3 | 12 |
| together | 6 | 15 |
| together | 9 | None → remove 12 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) | O(n) |
| Better | O(n), two passes | O(1) |
| Optimal | O(n), one pass | O(1) |

## Common pitfalls

- Not using a dummy node, which breaks when the head itself is removed.
- Moving `fast` only `n` steps, leaving `slow` on the node instead of before it.
- Returning `head` instead of `dummy.next`.

## Similar problems

- Middle of the Linked List
- Swapping Nodes in a Linked List
- Delete the Middle Node of a Linked List
