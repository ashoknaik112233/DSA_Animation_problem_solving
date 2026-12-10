## Intuition

If the total is odd, it's impossible. Otherwise the question is whether some subset adds up to **half the total**: a 0/1 knapsack with "can this sum be reached?" as the state.

## Brute force idea

Recursion: each item is either in the subset or not. O(2ⁿ).

## Better idea

Memoise the recursion on `(index, remaining target)`: O(n × target).

## Optimal idea

Keep the set of reachable sums as bits of one integer: start with `bits = 1` (sum 0) and for each item do `bits |= bits << x`. Check bit `target`. O(n × target / word size).

## Dry run

Optimal solution on `[3, 1, 5, 9, 2]`, target 10:

| item | reachable sums (≤ 10) |
|---|---|
| start | 0 |
| 3 | 0 3 |
| 1 | 0 1 3 4 |
| 5 | 0 1 3 4 5 6 8 9 |
| 9 | … 9 10 … ✓ |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2^n) | O(n) |
| Better | O(n * target) | O(n * target) |
| Optimal | O(n * target / 64) | O(target / 64) |

## Common pitfalls

- Forgetting the odd-total shortcut.
- Letting an item be used twice (iterate sums downwards in a 1-D table).
- Searching for a split into contiguous halves instead of any subset.

## Similar problems

- Target Sum
- Partition to K Equal Sum Subsets
- Last Stone Weight II
