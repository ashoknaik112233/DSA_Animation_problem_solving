## Intuition

The smallest card left has nothing smaller to join, so it **must start** a group: smallest, smallest + 1, …, smallest + groupSize - 1. Remove that group and repeat.

## Brute force idea

Keep a sorted list; take its first card and `list.remove` each next value. Each removal is O(n): O(n²) total.

## Better idea

Count the cards, then repeatedly take the smallest value with a non-zero count and decrement the next `groupSize` values. O(n·k) after sorting.

## Optimal idea

Walk the distinct values in sorted order. If value `v` still has count `c`, then `c` groups must start at `v`: subtract `c` from `v … v + k - 1` in one go, failing if any count would go negative. O(n log n).

## Dry run

Optimal solution on `[1, 1, 2, 3]`, groupSize 2:

| value | count | action |
|---|---|---|
| 1 | 2 | 2 groups start at 1: need two 2s, only one → False |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(n) |
| Better | O(n log n + n * k) | O(n) |
| Optimal | O(n log n) | O(n) |

## Common pitfalls

- Forgetting the quick check `len(hand) % groupSize == 0`.
- Starting groups at arbitrary cards instead of the smallest.
- Letting a count go negative without noticing.

## Similar problems

- Divide Array in Sets of K Consecutive Numbers
- Split Array into Consecutive Subsequences
- Task Scheduler
