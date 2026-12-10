## Intuition

Every stone up to the **farthest reach** so far can be reached. Walk left to right; if you ever stand beyond the farthest reach, you're stuck. Otherwise extend the reach with `i + nums[i]`.

## Brute force idea

Recursion that tries every jump length from every stone. Exponential.

## Better idea

DP from the end: `good[i]` is true if some jump from `i` lands on a good stone. O(n²) in the worst case.

## Optimal idea

One pass keeping `reach`, the farthest index reachable so far. If `i > reach`, return False. O(n) time, O(1) memory.

## Dry run

Optimal solution on `[3, 1, 0, 0, 5]`:

| i | nums[i] | reach |
|---|---|---|
| 0 | 3 | 3 |
| 1 | 1 | 3 |
| 2 | 0 | 3 |
| 3 | 0 | 3 |
| 4 | – | 4 > 3 → False |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | exponential | O(n) |
| Better | O(n^2) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Treating `nums[i]` as an exact jump length instead of a maximum.
- Continuing after `i` passes `reach`.
- Forgetting a single stone is already at the end.

## Similar problems

- Jump Game II
- Jump Game III
- Frog Jump
