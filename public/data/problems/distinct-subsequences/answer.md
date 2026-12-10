## Intuition

Walking through `s`, each letter is either **used** to match the next letter of `t` (only if they are equal) or **skipped**. The count from `(i, j)` is the sum of those two options.

## Brute force idea

Recursion on `(i, j)` trying both options. Exponential.

## Better idea

The same recursion with a memo on `(i, j)`: O(m·n).

## Optimal idea

`ways[j]` = number of ways to form `t[:j]` from the letters seen so far. For each letter of `s`, update `j` from right to left: `ways[j] += ways[j - 1]` when `t[j - 1]` matches. O(m·n) time, O(n) memory.

## Dry run

Optimal solution on `"banana"` / `"ban"`:

| letter | ways for "", b, ba, ban |
|---|---|
| start | 1 0 0 0 |
| b | 1 1 0 0 |
| a | 1 1 1 0 |
| n | 1 1 1 1 |
| a | 1 1 2 1 |
| n | 1 1 2 3 |
| a | 1 1 3 3 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2^m) | O(m) |
| Better | O(m * n) | O(m * n) |
| Optimal | O(m * n) | O(n) |

## Common pitfalls

- Updating the row left to right, so one letter of `s` is used twice.
- Forgetting that the empty `t` can be formed in exactly one way.
- Counting distinct resulting strings instead of distinct position choices.

## Similar problems

- Longest Common Subsequence
- Number of Matching Subsequences
- Edit Distance
