## Intuition

After `k` jumps, the stones you could be on form a **window** `[start, end]`. The next window ends at the farthest point any stone in the current window can reach. Count windows until the last stone is inside one.

## Brute force idea

Recursion returning `1 + min(jumps from each landing stone)`. Exponential.

## Better idea

DP: `jumps[j] = min(jumps[i] + 1)` over all `i` that can reach `j`. O(n²).

## Optimal idea

Greedy BFS: track `end` (edge of the current window) and `far` (farthest reach found inside it). When `i` reaches `end`, take a jump and set `end = far`. O(n), O(1) memory.

## Dry run

Optimal solution on `[2, 1, 2, 1, 3, 1]`:

| i | far | end | jumps |
|---|---|---|---|
| 0 | 2 | 0 → 2 | 1 |
| 1 | 2 | 2 | 1 |
| 2 | 4 | 2 → 4 | 2 |
| 3 | 4 | 4 | 2 |
| 4 | 7 | 4 → 7 | 3 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | exponential | O(n) |
| Better | O(n^2) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Counting a jump at the last stone itself (loop only to `n - 2`).
- Greedily jumping to the stone with the largest value instead of the farthest reach.
- Forgetting the single-stone case.

## Similar problems

- Jump Game
- Video Stitching
- Minimum Number of Taps to Open to Water a Garden
