## Intuition

Thinking about the **first** balloon to burst is messy, because its neighbours change afterwards. Think about the **last** balloon `k` to burst between two fixed walls `l` and `r` instead: at that moment its neighbours are exactly `l` and `r`, and the balloons on each side were burst independently.

## Brute force idea

Try every order: recursively burst each remaining balloon and recurse on the rest. O(n!).

## Better idea

Memoise on the tuple of balloons still standing: at most 2ⁿ states.

## Optimal idea

Pad with `1` at both ends. `best(l, r) = max over k in (l, r) of vals[l]·vals[k]·vals[r] + best(l, k) + best(k, r)`. Fill by increasing interval length: O(n³) time, O(n²) memory.

## Dry run

Optimal solution on `[2, 4, 3]`, padded to `1 2 4 3 1`:

| walls | balloons inside | best | burst last |
|---|---|---|---|
| 2 … 3 | 4 | 24 | 4 |
| 1 … 3 | 2, 4 | 30 | 2 (1·2·3 + 24) |
| 2 … 1 | 4, 3 | 30 | 3 (2·3·1 + 24) |
| 1 … 1 | 2, 4, 3 | 33 | 3 (1·3·1 + 30) |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n!) | O(n) |
| Better | O(n^2 * 2^n) | O(2^n) |
| Optimal | O(n^3) | O(n^2) |

## Common pitfalls

- Choosing the first balloon to burst, which doesn't split into independent parts.
- Forgetting the padding 1s at both ends.
- Filling the table in an order where the smaller intervals aren't ready.

## Similar problems

- Minimum Cost to Merge Stones
- Minimum Score Triangulation of Polygon
- Strange Printer
