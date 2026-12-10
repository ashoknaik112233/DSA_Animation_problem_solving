## Intuition

If a newer value is bigger than an older one, the older one can **never** be a maximum again (the newer one stays in the window longer). So we only need the values that are larger than everything after them: a decreasing sequence.

## Brute force idea

For each window, compute `max` of its `k` values. O(n·k).

## Better idea

Push `(-value, index)` into a heap. Before reading the top, pop entries whose index has left the window. O(n log n).

## Optimal idea

Keep a deque of **indices** whose values are decreasing. For each new value: pop from the back while the back value is smaller, push the new index, drop the front if it left the window, and the front is the window's maximum. Every index enters and leaves once: O(n).

## Dry run

Optimal solution on `[2, 6, -1, 3, 1, 4, 5, 0]`, `k = 3` (deque shows values):

| i | value | deque after | output |
|---|---|---|---|
| 0 | 2 | 2 | – |
| 1 | 6 | 6 | – |
| 2 | -1 | 6, -1 | 6 |
| 3 | 3 | 6, 3 | 6 |
| 4 | 1 | 3, 1 (6 left) | 3 |
| 5 | 4 | 4 | 4 |
| 6 | 5 | 5 | 5 |
| 7 | 0 | 5, 0 | 5 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * k) | O(1) besides the output |
| Better | O(n log n) | O(n) |
| Optimal | O(n) | O(k) |

## Common pitfalls

- Storing values instead of indices, so you cannot tell when the front left the window.
- Popping with `<=` vs `<`: both work, but be consistent with duplicates.
- Emitting output before the first window is full.

## Similar problems

- Min Stack
- Shortest Subarray with Sum at Least K
- Constrained Subsequence Sum
