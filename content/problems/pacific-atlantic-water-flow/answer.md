## Intuition

Turn the question around: instead of asking where water from each cell can go, ask which cells water could have come **from** to reach an ocean. Start at an ocean's border and climb to neighbours that are **at least as high**. Cells reached from both oceans are the answer.

## Brute force idea

From every cell, run one downhill search to see if it reaches the Pacific and a second one for the Atlantic. O((m·n)²).

## Better idea

From every cell, run one search that tracks both oceans and stops early once both have been reached. Still O((m·n)²) worst case, but less work.

## Optimal idea

Two reverse floods, one from each ocean's border cells, moving only uphill or level. Each cell is visited at most once per flood: O(m·n). Return the intersection.

## Dry run

Optimal solution on Example 1:

| flood | starts | climbs to | reached set |
|---|---|---|---|
| Pacific | top row, left column | 9 (from 8), 4 (from 3), 5 (from 4), 6 (from 5) | every cell |
| Atlantic | bottom row, right column | 9 (from 4/6), 8 (from 7) | all but (0,0), (0,1) |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O((m * n)^2) | O(m * n) |
| Better | O((m * n)^2) worst case | O(m * n) |
| Optimal | O(m * n) | O(m * n) |

## Common pitfalls

- Flooding downhill from the borders instead of uphill.
- Using `<` instead of `<=`, so equal heights block the flow.
- Forgetting that a corner cell can touch both oceans.

## Similar problems

- Number of Islands
- Surrounded Regions
- Swim in Rising Water
