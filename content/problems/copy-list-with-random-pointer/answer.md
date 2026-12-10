## Intuition

Creating new nodes is easy; the hard part is pointing each copy's `random` at the **copy** of the right node. We need a fast way to go from an original node to its copy.

## Brute force idea

Make copies in order. For each original node, find the position of its random target by walking from the head, then walk the copied list to the same position. O(n²).

## Better idea

A dictionary `copy_of[original] = copy`. One pass creates the copies, a second pass sets `next` and `random` through the dictionary. O(n) time, O(n) space.

## Optimal idea

Weave the copies into the original list (`A → A' → B → B' …`). Then `A'.random = A.random.next`. Finally unweave the two lists. O(n) time, O(1) extra space.

## Dry run

Optimal solution on `[[4, 1], [6, 1]]` (originals A=4, B=6):

| phase | list |
|---|---|
| weave | A → A' → B → B' |
| set randoms | A'.random = B.next = B', B'.random = B.next = B' |
| unweave | A → B and A' → B' |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(n) for the copies |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(1) besides the copies |

## Common pitfalls

- Pointing a copy's `random` at an original node (a shallow copy).
- Forgetting `random = None` nodes when weaving.
- Not restoring the original list's `next` pointers when unweaving.

## Similar problems

- Clone Graph
- Clone Binary Tree With Random Pointer
- Copy List
