## Intuition

Greedy (largest coin first) can fail, as Example 1 shows. Instead: the best way to make `a` is one coin `c` plus the best way to make `a - c`, for whichever `c` gives the smallest total.

## Brute force idea

Recursion: `fewest(a) = 1 + min(fewest(a - c))` over all coins. Exponential, because the same amounts are reached by many routes.

## Better idea

The same recursion with a memo on the amount: O(amount × coins).

## Optimal idea

Bottom-up table `dp[0..amount]` with `dp[0] = 0`: for each amount, try every coin. O(amount × coins) with no recursion.

## Dry run

Optimal solution, `coins = [1, 4, 5]`, `amount = 8`:

| amount | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| dp | 0 | 1 | 2 | 3 | 1 | 1 | 2 | 3 | 2 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(coins^amount) | O(amount) |
| Better | O(amount * coins) | O(amount) |
| Optimal | O(amount * coins) | O(amount) |

## Common pitfalls

- Using greedy largest-coin-first.
- Returning `inf` instead of -1 when the amount is impossible.
- Forgetting `amount = 0` needs 0 coins.

## Similar problems

- Coin Change II
- Perfect Squares
- Minimum Cost For Tickets
