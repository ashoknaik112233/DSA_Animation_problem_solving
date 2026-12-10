## Intuition

Words belong together when they have the same *signature* – something that ignores letter order. If we can compute a signature for each word, grouping becomes a dictionary problem: signature → list of words.

## Brute force idea

Keep a list of groups. For each word, compare it with the first word of every existing group (an anagram check), and append it to the matching group or start a new one. With `g` groups this costs O(n · g · k log k) for words of length `k` – up to O(n² · k log k).

## Better idea

Use the sorted letters as the signature: `"tops" → "opst"`. Store groups in a dictionary keyed by that string. Every word is sorted once and placed in O(1), so the total is O(n · k log k).

## Optimal idea

Avoid sorting by counting: the signature is a tuple of 26 letter counts. Building it is O(k) per word, so the total is O(n · k). For short words the two approaches are close in practice (the count version even runs more Python lines in the animation), but the counting signature wins as words get long.

## Dry run

Optimal solution on `["stop", "pots", "rat", "tops", "art", "cab"]` (counts shown as letters for readability):

| word | signature | groups after |
|---|---|---|
| stop | o1 p1 s1 t1 | {opst: [stop]} |
| pots | o1 p1 s1 t1 | {opst: [stop, pots]} |
| rat | a1 r1 t1 | + {art: [rat]} |
| tops | o1 p1 s1 t1 | opst: [stop, pots, tops] |
| art | a1 r1 t1 | art: [rat, art] |
| cab | a1 b1 c1 | + {abc: [cab]} |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n² · k log k) | O(n · k) |
| Better | O(n · k log k) | O(n · k) |
| Optimal | O(n · k) | O(n · k) |

## Common pitfalls

- Using a list as a dictionary key – lists are not hashable; convert to a tuple.
- Joining counts without a separator (`"11"` could mean 1,1 or 11).
- Forgetting the empty string, which is a valid word with its own group.

## Similar problems

- Valid Anagram
- Group Shifted Strings
- Find All Anagrams in a String
