## Intuition

Every value is either **in** or **out** of a subset: two choices per value, `2ⁿ` subsets in total. Any method that walks all those choices once is as good as it gets: O(n·2ⁿ) to write the output.

## Brute force idea

Count a bitmask from `0` to `2ⁿ - 1`; bit `i` says whether `nums[i]` is in the subset. Each mask reads all `n` bits.

## Better idea

Start with `[[]]`. For each value, copy every subset collected so far and add the value to the copy. Each subset is made from one earlier subset plus one value.

## Optimal idea

Backtracking with one shared `path`: at index `i`, record the current path, then for each later value add it, recurse, and remove it. O(n·2ⁿ) for the output, O(n) working memory.

## Dry run

Better solution on `[4, 7, 9]`:

| value | subsets after |
|---|---|
| – | [] |
| 4 | [] [4] |
| 7 | [] [4] [7] [4,7] |
| 9 | … plus [9] [4,9] [7,9] [4,7,9] |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * 2^n) | O(n * 2^n) for the output |
| Better | O(n * 2^n) | O(n * 2^n) for the output |
| Optimal | O(n * 2^n) | O(n) working memory besides the output |

## Common pitfalls

- Appending `path` itself instead of a copy, so every saved subset changes later.
- Forgetting the empty subset.
- Re-using earlier values and producing `[7, 4]` as well as `[4, 7]`.

## Similar problems

- Subsets II
- Combinations
- Letter Case Permutation
