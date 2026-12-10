## Intuition

Look at the best slice that **ends at** position `i`. Either it is `nums[i]` alone, or it extends the best slice ending at `i - 1`. Extending only helps when that earlier sum is positive – a negative running total is dead weight and should be dropped.

## Brute force idea

Try every start `i` and end `j`, and add up `nums[i..j]` from scratch with an inner loop. O(n²) slices × O(n) summing = O(n³).

## Better idea

Fix the start `i` and extend the end `j` one step at a time, keeping a running sum. Each slice's total now costs O(1), so the whole search is O(n²).

## Optimal idea (Kadane's algorithm)

Walk once, keeping `current` = best sum of a slice ending here and `best` = best seen anywhere:

`current = max(x, current + x)`, then `best = max(best, current)`.

One pass: O(n) time, O(1) space. Starting `current` and `best` at `nums[0]` makes all-negative inputs work.

## Dry run

Optimal solution on `nums = [3, -4, 5, -1, 2, -6, 4]`:

| x | current = max(x, current + x) | best |
|---|---|---|
| 3 | 3 | 3 |
| -4 | max(-4, -1) = -1 | 3 |
| 5 | max(5, 4) = 5 | 5 |
| -1 | max(-1, 4) = 4 | 5 |
| 2 | max(2, 6) = 6 | **6** |
| -6 | max(-6, 0) = 0 | 6 |
| 4 | max(4, 4) = 4 | 6 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n³) | O(1) |
| Better | O(n²) | O(1) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Starting `best` at 0: an all-negative list would wrongly return 0.
- Resetting `current` to 0 *before* adding `x` handles negatives incorrectly unless `best` is updated first.
- Returning the slice instead of its sum (or vice versa) – read what is asked.

## Similar problems

- Maximum Product Subarray
- Best Time to Buy and Sell Stock
- Maximum Sum Circular Subarray
- Longest Turbulent Subarray
