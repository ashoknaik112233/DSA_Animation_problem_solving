## Intuition

Each palindrome is found exactly once by growing from its centre. Every time an expansion step succeeds, one more palindrome has been found.

## Brute force idea

Check every substring by reversing it and count the palindromes. O(n³).

## Better idea

DP table `pal[i][j]`, filled by increasing length; count the true entries. O(n²) time and memory.

## Optimal idea

Expand around each of the `2n - 1` centres and add one for every successful step. O(n²) time, O(1) memory.

## Dry run

Optimal solution on `"abba"`:

| centre | palindromes found | total |
|---|---|---|
| a | a | 1 |
| gap a·b | – | 1 |
| b | b | 2 |
| gap b·b | bb, abba | 4 |
| b | b | 5 |
| gap b·a | – | 5 |
| a | a | 6 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^3) | O(n) |
| Better | O(n^2) | O(n^2) |
| Optimal | O(n^2) | O(1) |

## Common pitfalls

- Counting distinct palindromes instead of all positions.
- Forgetting even-length centres.
- Recomputing palindrome checks from scratch for each substring.

## Similar problems

- Longest Palindromic Substring
- Palindrome Partitioning
- Count Different Palindromic Subsequences
