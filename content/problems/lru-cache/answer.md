## Intuition

We need two things at once: find a key instantly (a dictionary) and know the **usage order** with cheap updates (a doubly linked list, newest at one end). The dictionary maps keys to list nodes, so we can unlink a node in O(1).

## Brute force idea

Keep a list of `[key, value]` pairs in usage order. Every `get` and `put` searches the list and moves the pair to the end. O(capacity) per operation.

## Better idea

A dictionary for values plus a separate list for the order. Lookups are O(1), but moving a key to the end of the order list still means `list.remove`: O(capacity).

## Optimal idea

Dictionary `key → node` and a doubly linked list with sentinel `head` (oldest side) and `tail` (newest side). Use = unlink + append before `tail`; evict = unlink `head.next`. Every operation is O(1).

## Dry run

Optimal solution on Example 1:

| op | order (old → new) | result |
|---|---|---|
| put 1 | 1 | None |
| put 2 | 1 2 | None |
| get 1 | 2 1 | 10 |
| put 3 | 1 3 (2 evicted) | None |
| get 2 | 1 3 | -1 |
| get 3 | 1 3 | 30 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(capacity) per operation | O(capacity) |
| Better | O(1) lookup, O(capacity) to reorder | O(capacity) |
| Optimal | O(1) per operation | O(capacity) |

## Common pitfalls

- Forgetting that `get` also refreshes a key.
- Updating an existing key without moving it to the newest end.
- Deleting the evicted key from the list but not from the dictionary.

## Similar problems

- LFU Cache
- Design Browser History
- Design In-Memory File System
