## Intuition

Build combinations in **non-decreasing order of index**: after picking candidate `i`, only candidates `i, i+1, …` may follow. Then `[2, 3, 3]` is built once and never as `[3, 2, 3]`.

## Brute force idea

Recurse over **any** candidate at every step, collect every sequence that hits the target, and remove duplicates by sorting each one into a set. Many orderings of the same combination are generated and thrown away.

## Better idea

Backtracking with a start index so each combination is generated exactly once; stop a branch when the remaining amount goes below zero.

## Optimal idea

Same, but sort the candidates first: as soon as one candidate is bigger than the remaining amount, every later one is too, so `break` out of the loop.

## Dry run

Optimal solution on `[2, 3, 5]` (sorted), `target = 8`:

| path | remaining | action |
|---|---|---|
| 2 2 2 2 | 0 | record |
| 2 2 2 | 2 | 3 > 2 → break |
| 2 3 3 | 0 | record |
| 3 5 | 0 | record |
| 5 | 3 | 5 > 3 → break |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | exponential, with many duplicate orderings | O(target) recursion plus the seen set |
| Better | O(N^(T/M)) in the worst case | O(T/M) recursion depth |
| Optimal | O(N^(T/M)) worst case, far fewer branches in practice | O(T/M) recursion depth |

## Common pitfalls

- Restarting the loop at 0, which creates the same combination in different orders.
- Passing `i + 1` instead of `i`, which forbids reusing a value.
- Saving the shared path list instead of a copy.

## Similar problems

- Combination Sum II
- Coin Change II
- Combination Sum IV
