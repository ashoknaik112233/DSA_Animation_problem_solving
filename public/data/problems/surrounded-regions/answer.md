## Intuition

A region survives exactly when it touches the edge. So start from the `"O"`s **on the edge**, mark everything connected to them as safe, and capture every other `"O"`.

## Brute force idea

For every `"O"`, search its region to see whether it reaches the edge. A region of size k is searched k times: O((m·n)²).

## Better idea

Search each region once with a shared visited set; if the region never touched the edge, flip all its cells. O(m·n).

## Optimal idea

Flood from the edge `"O"`s, marking them `"S"` (safe). Then one sweep: `"O"` → `"X"` (captured) and `"S"` → `"O"` (restored). O(m·n), no extra sets.

## Dry run

Optimal solution on Example 1:

| step | cells |
|---|---|
| edge O's | (2,4) |
| flood marks S | (2,4) (2,3) (1,3) |
| sweep O → X | (1,1) (2,1) |
| sweep S → O | (1,3) (2,3) (2,4) |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O((m * n)^2) | O(m * n) |
| Better | O(m * n) | O(m * n) |
| Optimal | O(m * n) | O(m * n) recursion in the worst case |

## Common pitfalls

- Flipping cells while still exploring, which breaks later border checks.
- Forgetting to restore the temporary marker.
- Treating diagonal neighbours as connected.

## Similar problems

- Number of Islands
- Pacific Atlantic Water Flow
- Number of Enclaves
