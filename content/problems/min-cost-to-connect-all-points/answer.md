## Intuition

The cheapest way to connect everything is a **minimum spanning tree**. A safe rule: the cheapest edge leaving the part already connected is always part of some cheapest solution.

## Brute force idea

Grow the tree one point at a time, and at each step scan **every pair** (inside, outside) for the cheapest link. O(n³).

## Better idea

Kruskal: list all `n(n-1)/2` edges, sort them, and add each edge whose ends are in different union-find sets. O(n² log n).

## Optimal idea

Prim's algorithm for a dense graph: keep `best[i]`, the cheapest link from point `i` to the tree. Each step picks the outside point with the smallest `best` and updates the others. O(n²) with no edge list.

## Dry run

Optimal solution on Example 1:

| add point | cost | best (B, C, D) after |
|---|---|---|
| A (0,0) | 0 | 5, 6, 12 |
| B (1,4) | 5 | –, 6, 7 |
| C (5,1) | 6 | –, –, 6 |
| D (6,6) | 6 | total 17 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^3) | O(n) |
| Better | O(n^2 log n) | O(n^2) |
| Optimal | O(n^2) | O(n) |

## Common pitfalls

- Using straight-line distance instead of Manhattan distance.
- Adding an edge whose ends are already connected (in Kruskal).
- Building a heap of all n² edges when a simple O(n²) Prim is enough.

## Similar problems

- Connecting Cities With Minimum Cost
- Optimize Water Distribution in a Village
- Network Delay Time
