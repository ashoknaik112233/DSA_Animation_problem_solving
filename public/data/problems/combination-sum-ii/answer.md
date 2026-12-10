## Intuition

This is Subsets II with a sum filter: sort, use each index at most once (`i + 1` in the recursion), skip equal neighbours at the same depth, and stop when a value exceeds what remains.

## Brute force idea

Try every subset via bitmasks, keep those that sum to the target, and remove duplicates with a set of sorted tuples. O(n·2ⁿ).

## Better idea

Backtracking that stops when the running sum exceeds the target, still using a set to remove duplicate combinations.

## Optimal idea

Sorted backtracking with two prunes: `continue` on a value equal to the previous one at the same depth, and `break` when the value is bigger than the remaining amount. No duplicates are ever built.

## Dry run

Optimal solution on `[1, 1, 2, 2, 5, 6]` (sorted), `target = 8`:

| path | remaining | note |
|---|---|---|
| 1 1 | 6 | then 2 → 4, 2 → 2, 5 too big; 6 → record [1,1,6] |
| 1 2 | 5 | 2 → 3 …; 5 → record [1,2,5] |
| 1 (second 1) | – | skipped at depth 1 |
| 2 6 | 0 | record [2,6] |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * 2^n) | O(n * 2^n) |
| Better | O(2^n) worst case | O(n) recursion plus the set |
| Optimal | O(2^n) worst case, heavily pruned | O(n) recursion |

## Common pitfalls

- Passing `i` instead of `i + 1`, which reuses the same bill.
- Skipping duplicates with `i > 0` instead of `i > start`, which loses `[1, 1, 6]`.
- Not sorting first.

## Similar problems

- Combination Sum
- Subsets II
- Combination Sum III
