## Intuition

After using `i` letters of `s1` and `j` of `s2`, the next letter of `s3` is `s3[i + j]`. It must come from `s1[i]` or `s2[j]`. Whether the rest works depends only on `(i, j)`.

## Brute force idea

Recursion that tries taking the next letter from `s1` and, failing that, from `s2`. Exponential when letters repeat.

## Better idea

Memoise on `(i, j)`: O(m·n).

## Optimal idea

Bottom-up table `ok[i][j]` (can the first `i + j` letters be formed), stored as a single row of length `n + 1`. O(m·n) time, O(n) memory.

## Dry run

Better solution on Example 1:

| (i, j) | next s3 letter | from |
|---|---|---|
| (0, 0) | a | s1 → (1, 0) |
| (1, 0) | a | s1 → (2, 0): dead end at x; try s2 → (1, 1) |
| (1, 1) | x | s2 → (1, 2) |
| (1, 2) | a | s1 → (2, 2) |
| (2, 2) | b | s1 → (3, 2) |
| (3, 2) | y | s2 → (3, 3) ✓ |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2^(m + n)) | O(m + n) |
| Better | O(m * n) | O(m * n) |
| Optimal | O(m * n) | O(n) |

## Common pitfalls

- Forgetting the length check `len(s1) + len(s2) == len(s3)`.
- Greedily preferring one string, which fails when both offer the same letter.
- Mixing up the 1-D update order.

## Similar problems

- Edit Distance
- Distinct Subsequences
- Longest Common Subsequence
