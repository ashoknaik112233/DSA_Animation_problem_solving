## Intuition

Let `best(i)` be the cheapest way from step `i` to the top: `cost[i] + min(best(i + 1), best(i + 2))`, and `best` is 0 at or beyond the top. The answer is `min(best(0), best(1))`.

## Brute force idea

Plain recursion on that formula. The same steps are recomputed again and again: O(2ⁿ).

## Better idea

The same recursion with a memo, so each step is computed once: O(n) time and O(n) memory.

## Optimal idea

Fill the answers from the top down with a loop, keeping only the last two values: O(n) time, O(1) memory.

## Dry run

Optimal solution on `[4, 9, 3, 8, 2]` (from the top backwards):

| step | cost | best = cost + min(next two) |
|---|---|---|
| 4 | 2 | 2 |
| 3 | 8 | 8 |
| 2 | 3 | 5 |
| 1 | 9 | 14 |
| 0 | 4 | 9 |

Answer: min(9, 14) = 9.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2^n) | O(n) recursion |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Treating the last step as the top (the top is past it).
- Forgetting that you may start on step 1.
- Adding the toll of the top, which has none.

## Similar problems

- Climbing Stairs
- House Robber
- Frog Jump
