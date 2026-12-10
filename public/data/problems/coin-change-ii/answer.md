## Intuition

To count combinations rather than orderings, decide the coins **one value at a time**: how many of the first coin, then how many of the second, and so on. Each combination is then built in exactly one way.

## Brute force idea

Recursion on `(i, remaining)`: either use coin `i` again or move on to coin `i + 1`. Exponential.

## Better idea

The same recursion memoised on `(i, remaining)`: O(coins × amount).

## Optimal idea

`ways[a]` counts combinations for amount `a`. For each coin (outer loop) and each amount upwards (inner loop), `ways[a] += ways[a - coin]`. O(coins × amount) time, O(amount) memory.

## Dry run

Optimal solution, `amount = 6`, `coins = [1, 3, 4]`:

| after coin | ways[0..6] |
|---|---|
| start | 1 0 0 0 0 0 0 |
| 1 | 1 1 1 1 1 1 1 |
| 3 | 1 1 1 2 2 2 3 |
| 4 | 1 1 1 2 3 3 4 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | exponential | O(amount) |
| Better | O(coins * amount) | O(coins * amount) |
| Optimal | O(coins * amount) | O(amount) |

## Common pitfalls

- Putting the amount loop outside the coin loop, which counts orderings.
- Returning 0 for amount 0 (the empty combination counts).
- Confusing this with Coin Change (fewest coins).

## Similar problems

- Coin Change
- Combination Sum IV
- Combination Sum
