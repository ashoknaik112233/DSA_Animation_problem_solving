## Intuition

Sort the values so equal ones sit together. At any depth of the search, choosing the **first** copy of a value covers every subset that starts with that value; choosing the second copy at the same depth would only repeat them.

## Brute force idea

Enumerate all `2ⁿ` bitmasks, sort each subset, and keep the ones not seen before in a set. O(n·2ⁿ log n).

## Better idea

Backtracking over the sorted values, recording each subset in a set of tuples to drop repeats. Fewer copies, but duplicates are still built and discarded.

## Optimal idea

Backtracking over the sorted values with `if i > start and nums[i] == nums[i - 1]: continue`. Every distinct subset is built exactly once.

## Dry run

Optimal solution on `[1, 3, 3]` (sorted):

| start | path | loop over | note |
|---|---|---|---|
| 0 | [] | 1, 3, 3 | second 3 skipped |
| 1 | [1] | 3, 3 | second 3 skipped |
| 2 | [1, 3] | 3 | taken (different depth) |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * 2^n * log n) | O(n * 2^n) |
| Better | O(n * 2^n) | O(n * 2^n) |
| Optimal | O(n * 2^n) | O(n) working memory besides the output |

## Common pitfalls

- Forgetting to sort first, so equal values are not adjacent.
- Using `i > 0` instead of `i > start`, which skips valid `[3, 3]`.
- Appending the shared path list instead of a copy.

## Similar problems

- Subsets
- Combination Sum II
- Permutations II
