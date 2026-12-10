## Intuition

For each house there are two choices: **skip** it (keep the best total so far) or **take** it (its coins plus the best total two houses back). The better of the two is the best total up to that house.

## Brute force idea

Recursion: `rob(i) = max(rob(i + 1), nums[i] + rob(i + 2))`. Recomputes the same suffixes: O(2ⁿ).

## Better idea

The same recursion with a memo: O(n) time and memory.

## Optimal idea

One pass with two variables, `prev` (best up to the previous house) and `prev2` (two houses back): `cur = max(prev, prev2 + x)`. O(n) time, O(1) memory.

## Dry run

Optimal solution on `[6, 1, 2, 8, 3]`:

| house | coins | skip (prev) | take (prev2 + x) | best |
|---|---|---|---|---|
| 0 | 6 | 0 | 6 | 6 |
| 1 | 1 | 6 | 1 | 6 |
| 2 | 2 | 6 | 8 | 8 |
| 3 | 8 | 8 | 14 | 14 |
| 4 | 3 | 14 | 11 | 14 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2^n) | O(n) recursion |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Greedily taking every other house (even or odd indices only).
- Updating `prev2` before computing the new value.
- Not handling a single house.

## Similar problems

- House Robber II
- Delete and Earn
- Min Cost Climbing Stairs
