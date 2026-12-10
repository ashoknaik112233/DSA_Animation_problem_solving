## Intuition

Scan the grid. The first time you meet an unvisited land cell you have found a **new island**: count it, then flood-fill from it so every cell of that island is marked and never counted again.

## Brute force idea

Give every land cell its own label and keep sweeping the grid, replacing each label with the smallest label among its land neighbours, until nothing changes. The number of distinct labels left is the answer. Each sweep is O(m·n) and it can take many sweeps.

## Better idea

Breadth-first search from each new land cell, with a `visited` set. Every cell is visited once: O(m·n) time and O(m·n) extra memory.

## Optimal idea

Depth-first search that **sinks** the land it visits by setting it to `"0"`. No visited set is needed, and each cell is still touched once: O(m·n) time.

## Dry run

Optimal solution on Example 1:

| scan reaches | land? | action | count |
|---|---|---|---|
| (0,0) | yes | sink (0,0) (0,1) (1,0) | 1 |
| (0,4) | yes | sink (0,4) (1,4) (1,3) | 2 |
| (2,2) | yes | sink (2,2) (3,2) (3,1) | 3 |
| (3,4) | yes | sink (3,4) | 4 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O((m * n)^2) in the worst case | O(m * n) |
| Better | O(m * n) | O(m * n) |
| Optimal | O(m * n) | O(m * n) recursion in the worst case |

## Common pitfalls

- Counting diagonal neighbours as connected.
- Comparing with the number `1` when the cells are the string `"1"`.
- Marking a cell visited only after popping it from the queue, so it gets queued twice.

## Similar problems

- Max Area of Island
- Surrounded Regions
- Number of Connected Components in an Undirected Graph
