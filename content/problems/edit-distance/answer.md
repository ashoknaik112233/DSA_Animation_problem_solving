## Intuition

Compare the first letters. If they match, no edit is needed for them. Otherwise one edit fixes them: replace (advance both), delete from `word1` (advance `word1`) or insert (advance `word2`). Take the cheapest.

## Brute force idea

Recursion trying all three edits at every mismatch: O(3^(m+n)).

## Better idea

Memoise on `(i, j)`: O(m·n) time and memory.

## Optimal idea

Bottom-up with one row: `row[j]` is the distance between the first `i` letters of `word1` and the first `j` of `word2`. O(m·n) time, O(n) memory.

## Dry run

Table for `"plan"` → `"pain"` (rows = plan, columns = "" p a i n):

| | "" | p | a | i | n |
|---|---|---|---|---|---|
| "" | 0 | 1 | 2 | 3 | 4 |
| p | 1 | 0 | 1 | 2 | 3 |
| l | 2 | 1 | 1 | 2 | 3 |
| a | 3 | 2 | 1 | 2 | 3 |
| n | 4 | 3 | 2 | 2 | 2 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(3^(m + n)) | O(m + n) |
| Better | O(m * n) | O(m * n) |
| Optimal | O(m * n) | O(n) |

## Common pitfalls

- Forgetting the base cases (an empty word needs `len(other)` edits).
- Adding an edit when the letters match.
- Overwriting the diagonal value before using it in the 1-D version.

## Similar problems

- Longest Common Subsequence
- One Edit Distance
- Delete Operation for Two Strings
