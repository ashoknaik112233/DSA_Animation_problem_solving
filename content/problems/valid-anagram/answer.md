## Intuition

Two strings are rearrangements of each other when they contain the same multiset of letters. Order does not matter; only *how many of each letter* does. So we either match letters one by one, put both strings into a canonical order, or simply count.

## Brute force idea

For every letter of `s`, search `t` for an unused equal letter and mark it as used. If some letter finds no partner, the answer is `False`. Each search can scan all of `t`, so this is O(n²).

## Better idea

Sort both strings. Rearrangements of each other become *identical* after sorting, so one comparison decides it. Sorting costs O(n log n). (In the animation this level looks very short because `sorted()` does its work inside one line; the real cost is hidden in the built-in.)

## Optimal idea

Count letters. Walk through `s` adding 1 for each letter and through `t` subtracting 1. If every count ends at zero, the multisets match. Different lengths can be rejected immediately. This is O(n) time and O(1) extra space, because there are at most 26 distinct letters.

## Dry run

Optimal solution on `s = "stressed"`, `t = "desserts"` (counts after each phase):

| phase | counts |
|---|---|
| after `s` | s: 3, t: 1, r: 1, e: 2, d: 1 |
| after `t` | s: 0, t: 0, r: 0, e: 0, d: 0 |
| check | every count is 0 → `True` |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n²) | O(n) for the "used" flags |
| Better | O(n log n) | O(n) for the sorted copies |
| Optimal | O(n) | O(1) – at most 26 keys |

## Common pitfalls

- Forgetting the length check: `"ab"` vs `"a"` would pass a one-directional comparison.
- Checking only that every letter of `s` appears in `t` (ignores repeat counts).
- For Unicode input, a fixed array of 26 is not enough – use a dictionary.

## Similar problems

- Group Anagrams
- Find All Anagrams in a String
- Permutation in String
- Ransom Note
