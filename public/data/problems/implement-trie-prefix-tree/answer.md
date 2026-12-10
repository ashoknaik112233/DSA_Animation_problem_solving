## Intuition

Words that share a beginning should share storage. A **trie** is a tree where each edge is a letter: following the letters of a prefix walks down one path, and a flag marks where a full word ends.

## Brute force idea

Keep a list of words. `search` compares with every word; `startsWith` checks every word's beginning. O(N·L) per query.

## Better idea

Keep a set of words and a set of **all prefixes** of every inserted word. Queries are O(L) hash lookups, but inserting costs O(L²) characters of prefixes.

## Optimal idea

A trie of nested dictionaries with an end marker. Insert, search and prefix checks all walk at most `L` nodes: O(L) each, and common prefixes are stored once.

## Dry run

Optimal solution on Example 1:

| op | walk | result |
|---|---|---|
| insert plan | p → l → a → n, mark end | None |
| search plan | reaches n, end marked | True |
| search pla | reaches a, no end mark | False |
| startsWith pla | path exists | True |
| insert pla | mark end at a | None |
| search pla | end marked now | True |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(N * L) per query | O(N * L) |
| Better | O(L^2) insert, O(L) query | O(N * L^2) |
| Optimal | O(L) per operation | O(total letters stored) |

## Common pitfalls

- Returning `True` for `search` when only a prefix matches.
- Forgetting the end marker for words that are prefixes of other words.
- Creating nodes during `search`, which pollutes the trie.

## Similar problems

- Design Add and Search Words Data Structure
- Word Search II
- Replace Words
