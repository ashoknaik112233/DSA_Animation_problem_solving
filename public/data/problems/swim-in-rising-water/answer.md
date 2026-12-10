## Intuition

The time needed for a route is its **highest tile**. We want the route whose highest tile is as low as possible (a minimax path). Checking "can I get across at level t?" is a simple flood fill, and the answers switch from no to yes at exactly one level.

## Brute force idea

Try `t = 0, 1, 2, …` and flood-fill at each level until the bottom-right corner is reachable. O(n⁴).

## Better idea

Because "reachable at level t" only switches from false to true once, binary-search `t` between the two corner heights and `n² - 1`. O(n² log n).

## Optimal idea

Dijkstra-style search: a min-heap of `(highest tile so far, r, c)`. Always extend through the lowest available tile; the first time the corner is popped, its value is the answer. O(n² log n), in a single pass.

## Dry run

Optimal solution on Example 1:

| pop | level so far | push |
|---|---|---|
| 0 (0,0) | 0 | 1, 6 |
| 1 (1,0) | 1 | 2, 8 |
| 2 (2,0) | 2 | 7 |
| 6 (0,1) | 6 | 5 |
| 5 (0,2) | 6 | 4 |
| 4 (1,2) | 6 | 3 |
| 3 (2,2) | 6 | answer 6 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^4) | O(n^2) |
| Better | O(n^2 log n) | O(n^2) |
| Optimal | O(n^2 log n) | O(n^2) |

## Common pitfalls

- Adding heights along the path instead of taking their maximum.
- Forgetting the start tile's own height.
- Marking cells as visited when popped, but pushing them many times.

## Similar problems

- Path With Minimum Effort
- Network Delay Time
- Pacific Atlantic Water Flow
