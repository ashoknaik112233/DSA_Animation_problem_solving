## Intuition

For each length `k`, the best increasing subsequence of length `k` to keep is the one that ends with the **smallest** value, since it is the easiest to extend. Those tails are always sorted, so binary search finds where each new number fits.

## Brute force idea

Recursion that decides take/skip for each number, remembering the last value taken. Up to 2ⁿ subsequences.

## Better idea

`dp[i]` = length of the longest increasing subsequence ending at `i` = `1 + max(dp[j])` over `j < i` with `nums[j] < nums[i]`. O(n²).

## Optimal idea

Keep `tails`, where `tails[k]` is the smallest tail of an increasing subsequence of length `k + 1`. For each number, binary-search the first tail `≥` it and replace it (or append). The answer is `len(tails)`. O(n log n).

## Dry run

Optimal solution on `[4, 10, 4, 3, 8, 9]`:

| x | position | tails |
|---|---|---|
| 4 | append | [4] |
| 10 | append | [4, 10] |
| 4 | replace 4 | [4, 10] |
| 3 | replace 4 | [3, 10] |
| 8 | replace 10 | [3, 8] |
| 9 | append | [3, 8, 9] |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2^n) | O(n) |
| Better | O(n^2) | O(n) |
| Optimal | O(n log n) | O(n) |

## Common pitfalls

- Using `bisect_right`, which allows equal values (not strictly increasing).
- Reading `tails` as the actual subsequence; only its length is meaningful.
- Confusing subsequence (gaps allowed) with subarray.

## Similar problems

- Number of Longest Increasing Subsequence
- Russian Doll Envelopes
- Longest Increasing Path in a Matrix
