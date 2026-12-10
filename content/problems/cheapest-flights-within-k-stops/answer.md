## Intuition

"At most k stops" means "at most k + 1 flights". The best price using at most `i + 1` flights can be built from the best prices using at most `i` flights, one layer at a time.

## Brute force idea

DFS over every route from `src` that uses at most `k + 1` flights, keeping the cheapest that ends at `dst`. Exponential in the worst case.

## Better idea

Bellman-Ford limited to `k + 1` rounds. Each round relaxes every flight using a **copy** of the previous round's prices, so a round adds at most one flight. O(k·E).

## Optimal idea

A heap of `(price, city, flights used)`. Pop the cheapest state; the first time `dst` is popped is the answer. Skip a state if the city was already reached with fewer flights, since a cheaper pop came first. O(E·k·log(E·k)) worst case, usually much faster.

## Dry run

Better solution on Example 1 (k = 1 → 2 rounds):

| round | price 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| start | 0 | ∞ | ∞ | ∞ |
| 1 | 0 | 100 | 500 | ∞ |
| 2 | 0 | 100 | 200 | 600 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^(k+1)) in the worst case | O(k) |
| Better | O(k * E) | O(n) |
| Optimal | O(E * k * log(E * k)) worst case | O(n * k) |

## Common pitfalls

- Relaxing in place within a round, which lets one round chain several flights.
- Confusing stops (cities in between) with flights (k + 1).
- Plain Dijkstra without the stop count, which can discard a route that uses fewer stops.

## Similar problems

- Network Delay Time
- Minimum Cost to Reach Destination in Time
- Path with Maximum Probability
