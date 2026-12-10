## Intuition

Compare the first letters. If they match, they can both be used: `1 + lcs(rest, rest)`. If not, one of them is useless: `max(lcs(skip first of text1), lcs(skip first of text2))`.

## Brute force idea

Recursion on that rule. Mismatches branch in two, so it is exponential.

## Better idea

The same recursion memoised on `(i, j)`: O(m·n) time and memory.

## Optimal idea

Bottom-up, keeping one row of the table plus the diagonal value from the previous row: O(m·n) time, O(n) memory.

## Dry run

Better/optimal table for `"brick"` vs `"rock"` (rows = brick, columns = r o c k):

| | r | o | c | k |
|---|---|---|---|---|
| b | 0 | 0 | 0 | 0 |
| r | 1 | 1 | 1 | 1 |
| i | 1 | 1 | 1 | 1 |
| c | 1 | 1 | 2 | 2 |
| k | 1 | 1 | 2 | 3 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2^(m + n)) | O(m + n) |
| Better | O(m * n) | O(m * n) |
| Optimal | O(m * n) | O(n) |

## Common pitfalls

- Confusing subsequence (gaps allowed) with substring.
- Overwriting the diagonal value before using it in the 1-D version.
- Off-by-one indices between the strings and the table.

## Similar problems

- Edit Distance
- Shortest Common Supersequence
- Delete Operation for Two Strings
