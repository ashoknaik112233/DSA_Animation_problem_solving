## Intuition

Searching for each word separately repeats a lot of work. Instead, walk the board **once per starting cell** and follow the board letters down a trie of all words: we stop the moment the path is no longer the beginning of any word.

## Brute force idea

For each word, try every starting cell and run a backtracking search for that word. O(W · m·n · 4^L).

## Better idea

Put every prefix of every word in a set. Run one backtracking search from each cell, extending the current string only while it is a known prefix, and record strings that are whole words.

## Optimal idea

Build a trie of the words. DFS from each cell follows trie children; a node holding a word records it and clears it to avoid duplicates, and empty branches are pruned. The board is explored only along real word paths.

## Dry run

Optimal solution on Example 1, starting at `c` (0,0):

| path | trie node | found |
|---|---|---|
| c | c | – |
| c a | ca | – |
| c a t | cat | **cat** |
| c a r | car | – |
| c a r e | care | **care** |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(W * m * n * 4^L) | O(L) recursion |
| Better | O(m * n * 4^L) plus O(W * L^2) to build the prefix set | O(W * L^2) |
| Optimal | O(m * n * 4^L) worst case, heavily pruned in practice | O(W * L) for the trie |

## Common pitfalls

- Reusing a cell inside one word (mark it while it is on the path).
- Reporting the same word twice when it can be found along two paths.
- Restarting from scratch for each word.

## Similar problems

- Word Search
- Implement Trie (Prefix Tree)
- Concatenated Words
