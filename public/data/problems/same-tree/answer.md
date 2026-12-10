## Intuition

Two trees are the same when their roots match and their left subtrees are the same and their right subtrees are the same. Compare node pairs in lockstep.

## Brute force idea

Serialise both trees completely (including `None` markers) and compare the two lists. O(n) time and O(n) space, and it never stops early.

## Better idea

Iterative comparison with a stack of node pairs, returning `False` at the first mismatch. O(n) time, O(n) stack in the worst case.

## Optimal idea

Recursive comparison: both `None` → same; one `None` or different values → different; otherwise compare left pairs and right pairs. O(n) time, O(h) stack, stops at the first difference.

## Dry run

Optimal solution on `p = [3, 1]`, `q = [3, None, 1]`:

| pair | result |
|---|---|
| (3, 3) | values match → check children |
| (1, None) | one side missing → `False` |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) | O(n) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(h) |

## Common pitfalls

- Comparing only the values in traversal order: different shapes can give the same order.
- Forgetting to check that both nodes are `None`.
- Comparing node objects with `==` instead of their values.

## Similar problems

- Symmetric Tree
- Subtree of Another Tree
- Leaf-Similar Trees
