## Intuition

Once a part contains a letter, it must stretch at least to that letter's **last** occurrence. Grow the part's end to cover every letter inside it, and cut as soon as you reach the end.

## Brute force idea

For each possible cut position, check that no letter appears on both sides. O(n²).

## Better idea

Each letter covers the span from its first to its last occurrence. Sort the spans and merge overlapping ones; the merged spans are the parts. O(n + 26 log 26).

## Optimal idea

Record each letter's last index. Walk through `s` keeping `end = max(end, last[ch])`; when `i == end`, close the part. O(n), one pass after the setup.

## Dry run

Optimal solution on `"abacdcdeff"` (last: a2 b1 c5 d6 e7 f9):

| i | ch | end | cut? |
|---|---|---|---|
| 0–2 | a b a | 2 | cut → 3 |
| 3–6 | c d c d | 6 | cut → 4 |
| 7 | e | 7 | cut → 1 |
| 8–9 | f f | 9 | cut → 2 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(n) |
| Better | O(n) | O(26) |
| Optimal | O(n) | O(26) |

## Common pitfalls

- Cutting at the first occurrence of a repeated letter.
- Returning the parts instead of their lengths.
- Forgetting to extend `end` for letters seen inside the part.

## Similar problems

- Merge Intervals
- Optimal Partition of String
- Jump Game II
