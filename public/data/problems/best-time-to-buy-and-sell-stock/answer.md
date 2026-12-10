## Intuition

If we sell on day `j`, the best purchase is simply the **cheapest price before day `j`**. So the problem is "for each day, what is the minimum so far?" – a running minimum.

## Brute force idea

Try every buy day `i` and every later sell day `j`, and keep the best `prices[j] - prices[i]`. O(n²) pairs.

## Better idea

Flip it around: for every buy day `i`, the best sale is the **maximum price after `i`**. Precompute `best_after[i]` (the highest price from day `i + 1` onwards) in one right-to-left pass, then one left-to-right pass computes every profit in O(1). Linear time, but it needs an O(n) helper array.

## Optimal idea

Do it in one pass with no array: keep `lowest` (the cheapest price seen so far) and `best` (the best profit so far). For each price, first try selling today (`price - lowest`), then update `lowest`. O(n) time, O(1) space.

## Dry run

Optimal solution on `prices = [9, 4, 6, 2, 8, 5, 7]`:

| day | price | profit if sold today | best | lowest after |
|---|---|---|---|---|
| 0 | 9 | 0 | 0 | 9 |
| 1 | 4 | 4 - 9 < 0 | 0 | 4 |
| 2 | 6 | 6 - 4 = 2 | 2 | 4 |
| 3 | 2 | 2 - 4 < 0 | 2 | 2 |
| 4 | 8 | 8 - 2 = 6 | **6** | 2 |
| 5 | 5 | 3 | 6 | 2 |
| 6 | 7 | 5 | 6 | 2 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n²) | O(1) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Using the global minimum and global maximum – the maximum might come *before* the minimum.
- Updating `lowest` before computing today's profit (allows buying and selling on the same day, which is harmless here but wrong in variants).
- Returning a negative number when prices only fall.

## Similar problems

- Best Time to Buy and Sell Stock II
- Best Time to Buy and Sell Stock with Cooldown
- Maximum Subarray
- Maximum Difference Between Increasing Elements
