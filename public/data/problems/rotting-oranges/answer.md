## Intuition

The rot spreads in rings, like ripples from several stones at once. Breadth-first search started from **all** rotten oranges together visits the oranges in exactly the order they rot, one ring per minute.

## Brute force idea

Simulate minute by minute: copy the grid, rot every fresh orange next to a rotten one, and repeat until nothing changes. Each minute costs O(m·n), and there can be O(m·n) minutes.

## Better idea

Same simulation without the copy: each minute, first **collect** the fresh oranges next to rotten ones, then rot them. Still O((m·n)²) in the worst case.

## Optimal idea

Multi-source BFS: put every rotten orange in the queue, count the fresh ones, and process the queue one level per minute. O(m·n).

## Dry run

Optimal solution on Example 1:

| minute | newly rotten | fresh left |
|---|---|---|
| 0 | (0,0) start | 5 |
| 1 | (0,1) (1,0) | 3 |
| 2 | (1,1) | 2 |
| 3 | (2,1) | 1 |
| 4 | (2,2) | 0 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O((m * n)^2) | O(m * n) |
| Better | O((m * n)^2) | O(m * n) |
| Optimal | O(m * n) | O(m * n) |

## Common pitfalls

- Counting a minute for the last level even though it rotted nothing.
- Rotting oranges during a scan so the rot spreads more than one step per minute.
- Returning 0 instead of -1 when fresh oranges remain.

## Similar problems

- Walls and Gates
- 01 Matrix
- Shortest Path in Binary Matrix
