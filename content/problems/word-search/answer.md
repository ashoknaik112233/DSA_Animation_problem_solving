## Intuition

Start from every cell that matches the first letter and grow the path one neighbour at a time, but only into neighbours that match the **next** letter and are not already on the path. Undo the mark when backing out.

## Brute force idea

From every cell, enumerate every non-repeating path of the word's length and compare the spelled string with the word only at the end. Huge numbers of paths are built for nothing.

## Better idea

DFS that stops as soon as a cell does not match the next letter, with a `visited` set for the current path.

## Optimal idea

Same DFS, but mark the current cell by overwriting it with `#` and restore it afterwards (no set), and first check that the board has enough of each letter, which rejects many words instantly.

## Dry run

Optimal solution, word `ream`:

| cell | letter | matches | next |
|---|---|---|---|
| (1,1) | r | r | look for e |
| (0,1) | e | e | look for a |
| (0,2) | a | a | look for m |
| (1,2) | m | m | done → True |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(m * n * 4^L) | O(L) |
| Better | O(m * n * 3^L) | O(L) |
| Optimal | O(m * n * 3^L), often rejected in O(m * n) | O(L) recursion |

## Common pitfalls

- Not restoring a cell after backtracking.
- Allowing diagonal moves.
- Checking bounds after reading the cell.

## Similar problems

- Word Search II
- Number of Islands
- Path with Maximum Gold
