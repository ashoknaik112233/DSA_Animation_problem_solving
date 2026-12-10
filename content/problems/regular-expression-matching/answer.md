## Intuition

Look at the start of the pattern. If the next pattern token is `x*`, either **skip** it (zero copies) or, if the current letter matches `x`, **use** one copy and stay on the same token. Otherwise the current letter must match and both move on.

## Brute force idea

Recursion on `(i, j)` following those rules. Stars can make it branch exponentially.

## Better idea

The same recursion with a memo on `(i, j)`: O(m·n).

## Optimal idea

Bottom-up table `dp[i][j]`: does `s[i:]` match `p[j:]`? Fill from the end. O(m·n) with no recursion.

## Dry run

Better solution on `"abbb"`, `"ab*"`:

| (i, j) | token | action |
|---|---|---|
| (0, 0) | a | match → (1, 1) |
| (1, 1) | b* | use one b → (2, 1) |
| (2, 1) | b* | use one b → (3, 1) |
| (3, 1) | b* | use one b → (4, 1) |
| (4, 1) | b* | skip → (4, 3): both ends ✓ |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | exponential in the worst case | O(m + n) |
| Better | O(m * n) | O(m * n) |
| Optimal | O(m * n) | O(m * n) |

## Common pitfalls

- Treating `*` as a wildcard on its own instead of a repeat of the previous token.
- Allowing a partial match of the string.
- Forgetting that `x*` can match zero letters at the very end of the string.

## Similar problems

- Wildcard Matching
- Edit Distance
- Interleaving String
