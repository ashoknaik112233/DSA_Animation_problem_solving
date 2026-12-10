## Intuition

Every path has a highest node. Through it, the best path is `node + best downward gain on the left + best downward gain on the right`, where a negative gain is replaced by 0 (we just don't go that way).

## Brute force idea

For each node, compute its best left and right downward gains with fresh recursive calls and update the answer. Gains are recomputed many times: O(n²).

## Better idea

Cache each node's best downward gain in a dictionary, so every gain is computed once. O(n) time, O(n) space.

## Optimal idea

One post-order DFS: compute left and right gains (clipped at 0), update `best` with `node + left + right`, and return `node + max(left, right)` to the parent. O(n) time, O(h) stack.

## Dry run

Optimal solution on `[-8, 9, 20, None, None, 15, 7]`:

| node | left gain | right gain | path through | returns |
|---|---|---|---|---|
| 9 | 0 | 0 | 9 | 9 |
| 15 | 0 | 0 | 15 | 15 |
| 7 | 0 | 0 | 7 | 7 |
| 20 | 15 | 7 | 42 | 35 |
| -8 | 9 | 35 | 36 | 27 |

Best = 42.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(h) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(h) |

## Common pitfalls

- Returning `node + left + right` to the parent: a path cannot fork twice.
- Starting `best` at 0, which fails when every value is negative.
- Not clipping negative gains to 0.

## Similar problems

- Diameter of Binary Tree
- Path Sum III
- Longest Univalue Path
