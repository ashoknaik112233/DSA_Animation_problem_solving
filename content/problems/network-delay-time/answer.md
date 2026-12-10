## Intuition

Each server receives the signal at its **shortest-path distance** from `k`. The answer is the largest of those distances. With non-negative weights, Dijkstra's algorithm computes them all.

## Brute force idea

Bellman-Ford: start with distance 0 at `k` and infinity elsewhere, then relax every edge, `n - 1` times. O(n·E).

## Better idea

Dijkstra with an array: repeatedly pick the unvisited server with the smallest known distance (an O(n) scan) and relax its outgoing links. O(n² + E).

## Optimal idea

Dijkstra with a min-heap of `(distance, server)`. Skip entries that are out of date. O(E log n).

## Dry run

Optimal solution on Example 1:

| pop | distance | updates |
|---|---|---|
| 1 | 0 | 2 → 4, 3 → 1 |
| 3 | 1 | 2 → 3 |
| 2 | 3 | 4 → 4 |
| 2 (old 4) | – | skip |
| 4 | 4 | answer = max = 4 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * E) | O(n) |
| Better | O(n^2 + E) | O(n + E) |
| Optimal | O(E log n) | O(n + E) |

## Common pitfalls

- Returning the distance of the last server popped instead of the maximum over all servers (they are the same with Dijkstra, but not with other orders).
- Not skipping stale heap entries.
- Forgetting nodes are numbered from 1.

## Similar problems

- Cheapest Flights Within K Stops
- Path with Maximum Probability
- Swim in Rising Water
