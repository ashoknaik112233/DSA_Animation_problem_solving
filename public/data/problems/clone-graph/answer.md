## Intuition

Walk the graph once. The first time you reach an original node, create its copy and remember the pair. When wiring neighbours, look the copy up instead of creating a second one, which is what stops cycles from looping forever.

## Brute force idea

First collect every original node (BFS) and make a copy of each in a parallel list. Then, for every edge, find the neighbour's position in the list by **linear search**. O(V² + V·E).

## Better idea

BFS with a dictionary `original → copy`: create a copy when a node is first discovered and append copies of neighbours as you go. O(V + E).

## Optimal idea

Recursive DFS with the same dictionary: `clone(node)` returns the existing copy if there is one, otherwise creates it, stores it, and clones its neighbours. O(V + E), with the shortest code.

## Dry run

Optimal solution on the square 1–2–3–4:

| call | new copy? | neighbours cloned |
|---|---|---|
| clone(1) | 1' | 2, 4 |
| clone(2) | 2' | 1 (exists), 3 |
| clone(3) | 3' | 2 (exists), 4 |
| clone(4) | 4' | 1, 3 (exist) |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(V^2 + V * E) | O(V) |
| Better | O(V + E) | O(V) |
| Optimal | O(V + E) | O(V) |

## Common pitfalls

- Storing the copy in the map **after** cloning neighbours, which recurses forever on a cycle.
- Returning the original node instead of its copy.
- Forgetting the empty graph (`None`).

## Similar problems

- Copy List with Random Pointer
- Clone Binary Tree With Random Pointer
- Course Schedule
