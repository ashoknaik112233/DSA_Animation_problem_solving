## Intuition

The new order alternates between the **front half** going forward and the **back half** going backward. Reverse the back half once, and the task becomes zipping two lists together.

## Brute force idea

For every front node, walk from it to the current tail, detach the tail and insert it right after the front node. Each walk is O(n): O(n²) total.

## Better idea

Store all nodes in an array, then relink with two indices moving inward from both ends. O(n) time, O(n) space.

## Optimal idea

Find the middle with slow/fast pointers, reverse the second half, then weave: one node from the first half, one from the reversed second half. O(n) time, O(1) space.

## Dry run

Optimal solution on `[1, 2, 3, 4, 5]`:

| step | first half | second half |
|---|---|---|
| split at middle | 1 → 2 → 3 | 4 → 5 |
| reverse second | 1 → 2 → 3 | 5 → 4 |
| weave | 1 → 5 → 2 → 4 → 3 | – |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(1) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Not cutting the list at the middle, which leaves a cycle.
- Off-by-one in the middle for even lengths.
- Changing node values instead of links.

## Similar problems

- Reverse Linked List
- Middle of the Linked List
- Palindrome Linked List
