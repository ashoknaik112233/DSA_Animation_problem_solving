## Intuition

Every palindrome has a **centre**: one letter (odd length) or the gap between two letters (even length). From each centre, the palindrome can be grown outwards for as long as the two ends match.

## Brute force idea

Check every substring by reversing it. O(n²) substrings × O(n) check = O(n³).

## Better idea

DP table: `pal[i][j]` is true when `s[i] == s[j]` and the inside `s[i+1..j-1]` is a palindrome. Fill by increasing length. O(n²) time and O(n²) memory.

## Optimal idea

Expand around each of the `2n - 1` centres while the characters match, and keep the longest. O(n²) time, O(1) memory.

## Dry run

Optimal solution on `"tracecars"`:

| centre | grows to | length |
|---|---|---|
| r (1) | r | 1 |
| c (3) | aca | 3 |
| e (4) | racecar | 7 |
| gaps | none match | 0 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^3) | O(n) |
| Better | O(n^2) | O(n^2) |
| Optimal | O(n^2) | O(1) |

## Common pitfalls

- Forgetting even-length palindromes (centres between letters).
- Off-by-one when slicing the result after the expansion overshoots.
- Filling the DP table by row instead of by length, so the inside isn't ready.

## Similar problems

- Palindromic Substrings
- Longest Palindromic Subsequence
- Palindrome Partitioning
