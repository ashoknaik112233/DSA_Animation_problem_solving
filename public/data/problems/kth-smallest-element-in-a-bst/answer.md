## Intuition

In-order traversal (left, node, right) of a BST visits values in **increasing** order. The k-th value it visits is the answer, so we can stop right there.

## Brute force idea

Collect every value, sort them, and pick index `k - 1`. O(n log n).

## Better idea

In-order traversal into a full list (already sorted), then pick index `k - 1`. O(n) time and space.

## Optimal idea

Iterative in-order traversal with a stack, counting visited nodes and returning as soon as the count reaches `k`. O(h + k) time, O(h) space.

## Dry run

Optimal solution on `[6, 3, 9, 2, 4, None, 11, 1]`, `k = 3`:

| visit | count |
|---|---|
| 1 | 1 |
| 2 | 2 |
| 3 | 3 → answer 3 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n log n) | O(n) |
| Better | O(n) | O(n) |
| Optimal | O(h + k) | O(h) |

## Common pitfalls

- Visiting the node before its left subtree (pre-order is not sorted).
- Off-by-one: `k` is 1-indexed.
- Building the full list when only the first `k` values are needed.

## Similar problems

- Binary Tree Inorder Traversal
- Second Minimum Node in a Binary Tree
- Validate Binary Search Tree
