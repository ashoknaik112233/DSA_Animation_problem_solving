## Intuition

Think of each word as a node, with an edge between words that differ in one letter. The shortest chain is the shortest path, which breadth-first search finds level by level.

## Brute force idea

BFS where, for each word taken from the queue, the neighbours are found by comparing it letter by letter with **every** word in the list. O(N²·L).

## Better idea

Precompute buckets keyed by wildcard patterns: `cold` belongs to `*old`, `c*ld`, `co*d`, `col*`. Words in the same bucket are neighbours, so each BFS step is a few dictionary lookups. O(N·L²).

## Optimal idea

Bidirectional BFS on the same buckets: grow a frontier from each end, always expanding the smaller one, and stop when they touch. Same worst case, but far fewer words are explored in practice.

## Dry run

Better solution on Example 1:

| level | words reached |
|---|---|
| 1 | cold |
| 2 | cord |
| 3 | card, word |
| 4 | ward, worm, wore |
| 5 | warm ✓ |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(N^2 * L) | O(N) |
| Better | O(N * L^2) | O(N * L^2) |
| Optimal | O(N * L^2) worst case, much less in practice | O(N * L^2) |

## Common pitfalls

- Returning the number of changes instead of the number of words.
- Forgetting to mark words visited when they are queued, which revisits them.
- Not checking first that `endWord` is in the list.

## Similar problems

- Word Ladder II
- Minimum Genetic Mutation
- Open the Lock
