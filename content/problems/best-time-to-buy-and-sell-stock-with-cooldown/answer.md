## Intuition

Each day you are in one of three states: **holding** a share, **just sold** (cooldown tomorrow), or **resting** (free to buy). Each state's best profit today follows from yesterday's states.

## Brute force idea

Recursion over days with a flag for holding: if holding, sell (skip a day) or keep; if not, buy or wait. O(2ⁿ).

## Better idea

Memoise on `(day, holding)`: O(n) time and memory.

## Optimal idea

Three variables per day: `hold = max(hold, rest - p)`, `sold = hold + p`, `rest = max(rest, sold_yesterday)`. O(n) time, O(1) memory.

## Dry run

Optimal solution on `[1, 4, 2, 7, 1, 5]`:

| price | hold | sold | rest |
|---|---|---|---|
| 1 | -1 | -∞ | 0 |
| 4 | -1 | 3 | 0 |
| 2 | -1 | 1 | 3 |
| 7 | -1 | 6 | 3 |
| 1 | 2 | 0 | 6 |
| 5 | 2 | 7 | 6 |

Answer: max(sold, rest) = 7.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2^n) | O(n) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Allowing a buy on the day right after a sale.
- Updating `rest` with today's `sold` instead of yesterday's.
- Returning `hold` (still owning a share) as the answer.

## Similar problems

- Best Time to Buy and Sell Stock II
- Best Time to Buy and Sell Stock with Transaction Fee
- House Robber
