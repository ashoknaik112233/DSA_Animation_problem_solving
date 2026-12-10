## Intuition

The **first** pre-order value is the root. In the in-order list, everything left of the root belongs to the left subtree and everything right of it to the right subtree. The sizes tell us how to split the pre-order list too, and the same rule applies recursively.

## Brute force idea

Take the root from `preorder[0]`, find it with `inorder.index`, slice both lists into left and right parts, and recurse. Searching and slicing cost O(n) per node: O(n²).

## Better idea

Build a dictionary `value → inorder index` once, and recurse on index ranges instead of slices, taking roots from a moving pre-order pointer. O(n) time, O(n) map.

## Optimal idea

Recurse with a **stop value**: build nodes from the pre-order pointer until the in-order pointer reaches the value that ends the current subtree. Both lists are read once with no dictionary. O(n) time, O(h) stack.

## Dry run

Brute force on Example 1:

| root | left inorder | right inorder |
|---|---|---|
| 8 | [2, 4, 6] | [10, 12] |
| 4 | [2] | [6] |
| 12 | [10] | [] |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(n^2) for the slices |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(h) |

## Common pitfalls

- Building the right subtree before the left one when using a shared pre-order pointer.
- Assuming values can repeat: the method needs distinct values.
- Off-by-one errors in the index ranges.

## Similar problems

- Construct Binary Tree from Inorder and Postorder Traversal
- Construct Binary Search Tree from Preorder Traversal
- Serialize and Deserialize Binary Tree
