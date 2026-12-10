## Intuition

Fill the positions one by one. For the first position there are `n` choices, then `n - 1`, and so on: `n!` orders. Backtracking walks exactly that tree of choices.

## Brute force idea

Generate every sequence of length `n` over the values (`nⁿ` of them) and keep those that use every value once. O(nⁿ · n).

## Better idea

Backtracking: append any value not yet in the path, recurse, remove it. O(n · n!) with an O(n) check for "already used".

## Optimal idea

Swap-based backtracking: to fill position `i`, swap each value from positions `i…n-1` into position `i`, recurse on `i + 1`, then swap back. No used-list and no membership checks.

## Dry run

Optimal solution on `[1, 2, 3]`:

| fix position 0 | fix position 1 | result |
|---|---|---|
| 1 | 2 / 3 | [1,2,3] [1,3,2] |
| 2 (swap 0↔1) | 1 / 3 | [2,1,3] [2,3,1] |
| 3 (swap 0↔2) | 2 / 1 | [3,2,1] [3,1,2] |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^n * n) | O(n * n!) for the output |
| Better | O(n^2 * n!) | O(n) recursion besides the output |
| Optimal | O(n * n!) | O(n) recursion besides the output |

## Common pitfalls

- Forgetting to swap back (undo) after the recursive call.
- Saving the working list instead of a copy.
- Using `in path` checks when values can repeat (that's Permutations II).

## Similar problems

- Permutations II
- Next Permutation
- Letter Case Permutation
