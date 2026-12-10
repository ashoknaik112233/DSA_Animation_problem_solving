## Intuition

The last move onto step `n` is either a 1-step (from step `n - 1`) or a 2-step (from step `n - 2`). So `ways(n) = ways(n - 1) + ways(n - 2)` – the Fibonacci recurrence – with `ways(0) = ways(1) = 1`.

## Brute force idea

Write the recurrence as plain recursion. It is correct, but the same subproblems are solved again and again: `ways(n - 2)` is computed inside `ways(n - 1)` *and* directly. The call tree roughly doubles each level, so the time is O(2ⁿ).

## Better idea

Memoise: store each `ways(k)` in a dictionary the first time it is computed and reuse it afterwards. Each `k` is solved once, so the time drops to O(n), at the cost of O(n) memory for the memo and the recursion stack.

## Optimal idea

Compute bottom-up. To get the next value we only need the previous two, so keep two variables and roll them forward `n` times. O(n) time, O(1) space, and no recursion.

## Dry run

Optimal solution on `n = 5` (`prev` = ways(k-1), `cur` = ways(k)):

| k | prev | cur |
|---|---|---|
| start | 1 | 1 |
| 2 | 1 | 2 |
| 3 | 2 | 3 |
| 4 | 3 | 5 |
| 5 | 5 | **8** |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2ⁿ) | O(n) call stack |
| Better | O(n) | O(n) memo + call stack |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Wrong base cases: `ways(0) = 1` (one way to stay at the bottom), not 0.
- Plain recursion with `n = 45` takes billions of calls – memoise or iterate.
- Off-by-one in the loop bounds of the bottom-up version.

## Similar problems

- Min Cost Climbing Stairs
- Fibonacci Number
- N-th Tribonacci Number
- House Robber
- Decode Ways
