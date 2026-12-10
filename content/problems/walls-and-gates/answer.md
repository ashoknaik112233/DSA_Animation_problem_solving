## Intuition

Distance to the nearest gate is a shortest-path question on an unweighted grid, which is what BFS answers. Starting the BFS from **all gates at once** means the first time a room is reached, it is reached from its nearest gate.

## Brute force idea

From every empty room, run a BFS until it finds a gate. O((m·n)²).

## Better idea

From each gate separately, run a BFS that lowers a room's value whenever it finds a shorter distance. O(g·m·n) for g gates.

## Optimal idea

One multi-source BFS seeded with every gate. A room is filled the first time it is reached and never touched again. O(m·n).

## Dry run

Optimal solution on Example 1 (gates at (0,2) and (2,0)):

| distance | rooms filled |
|---|---|
| 1 | (0,3) (1,2) (1,0) |
| 2 | (1,3) (1,1) (2,2) (0,0) |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O((m * n)^2) | O(m * n) |
| Better | O(g * m * n) for g gates | O(m * n) |
| Optimal | O(m * n) | O(m * n) |

## Common pitfalls

- Running a separate BFS per gate without the 'only if shorter' check.
- Walking through walls.
- Overwriting a room that already holds a smaller distance.

## Similar problems

- Rotting Oranges
- 01 Matrix
- Shortest Distance from All Buildings
