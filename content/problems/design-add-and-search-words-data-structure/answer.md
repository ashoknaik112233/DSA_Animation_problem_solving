## Intuition

Fixed letters narrow the search to one branch; a `.` has to try every branch. A trie makes the fixed letters cheap and limits the branching to the wildcard positions.

## Brute force idea

Store words in a list and compare the pattern with every word, letter by letter. O(N·L) per search.

## Better idea

Store words grouped by length; a pattern is only compared with words of its own length. Same worst case, much less work in practice.

## Optimal idea

A trie: `addWord` is O(L). `search` walks the trie, following the single child for a letter and trying all children for a `.`. With few dots this is close to O(L).

## Dry run

Optimal solution, searching `.at` after adding `cat` and `cut`:

| position | pattern | nodes tried |
|---|---|---|
| 0 | . | c |
| 1 | a | c → a |
| 2 | t | c → a → t, end marked → True |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(N * L) per search | O(N * L) |
| Better | O(N_L * L) per search, N_L = words of that length | O(N * L) |
| Optimal | O(L) to add, O(L) per search without dots | O(total letters stored) |

## Common pitfalls

- Matching patterns of different lengths.
- Returning after the first `.` branch fails instead of trying the others.
- Forgetting the end-of-word marker.

## Similar problems

- Implement Trie (Prefix Tree)
- Word Search II
- Prefix and Suffix Search
