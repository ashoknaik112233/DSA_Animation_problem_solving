## Intuition

If total gas is less than total cost, no start works. Otherwise: if starting at `s` runs dry just before station `j`, then **no station between `s` and `j` works either**, since each of them would arrive with even less fuel. So the next candidate is `j`.

## Brute force idea

Simulate the full loop from every station. O(n²).

## Better idea

Compute the running balance `gas[i] - cost[i]` from station 0. The start is the station right after the **lowest** balance (if the total is non-negative). Two passes and a list of prefix sums.

## Optimal idea

One pass: keep `tank` and `start`; when `tank` drops below zero, set `start = i + 1` and reset `tank`. Check the total at the end. O(n), O(1).

## Dry run

Optimal solution on Example 1 (differences 1, -2, 3, -2):

| i | diff | tank | start |
|---|---|---|---|
| 0 | 1 | 1 | 0 |
| 1 | -2 | -1 → reset | 2 |
| 2 | 3 | 3 | 2 |
| 3 | -2 | 1 | 2 |

Total 0 ≥ 0, so the answer is 2.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(1) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Forgetting the total-gas check.
- Restarting the search at `start + 1` instead of `i + 1`.
- Wrapping around twice in the simulation.

## Similar problems

- Maximum Subarray
- Jump Game
- Minimum Number of Refueling Stops
