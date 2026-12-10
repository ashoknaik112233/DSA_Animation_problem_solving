## Intuition

Choose the first piece: it must be a palindromic **prefix** of the string. Then partition the rest the same way. Backtracking over the possible first cuts covers every valid partition.

## Brute force idea

Try all `2ⁿ⁻¹` ways to place cuts between letters and keep the partitions where every piece is a palindrome. O(n·2ⁿ).

## Better idea

Backtracking: from position `start`, try each end `i`; only if `s[start..i]` is a palindrome, add it and recurse from `i + 1`. Each palindrome check costs O(n).

## Optimal idea

Precompute `pal[i][j]` (is `s[i..j]` a palindrome) with dynamic programming in O(n²), so every check during backtracking is O(1).

## Dry run

Optimal solution on `"abba"`:

| start | piece tried | palindrome? | partitions found |
|---|---|---|---|
| 0 | a | yes → recurse | a,b,b,a / a,bb,a |
| 0 | ab | no | – |
| 0 | abb | no | – |
| 0 | abba | yes | abba |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * 2^n) | O(n) |
| Better | O(n * 2^n) | O(n) recursion |
| Optimal | O(n * 2^n) | O(n^2) table |

## Common pitfalls

- Forgetting to remove the last piece when backtracking.
- Filling the palindrome table in the wrong order (`pal[i+1][j-1]` must be known first).
- Saving the shared path instead of a copy.

## Similar problems

- Palindromic Substrings
- Palindrome Partitioning II
- Word Break II
