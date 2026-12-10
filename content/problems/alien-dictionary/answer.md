## Intuition

Two neighbouring words reveal at most one fact: at the **first position where they differ**, the letter in the earlier word comes first. These facts are edges of a graph on letters, and the alphabet is a topological order of that graph.

## Brute force idea

Try every ordering of the letters that appear (`k!` of them) and keep the first one under which every adjacent pair of words is in order. Only workable for a handful of letters.

## Better idea

Build the letter edges, then DFS post-order with three states to produce a topological order, returning `""` on a cycle. O(total length of words).

## Optimal idea

Build the edges and run Kahn's algorithm on in-degrees. If fewer letters come out than appear in the words, there is a cycle. O(total length), no recursion.

## Dry run

Optimal solution on Example 1:

| pair | first difference | edge |
|---|---|---|
| cc, cb | c / b | c → b |
| cb, cd | b / d | b → d |
| cd, bd | c / b | c → b |
| bd, ba | d / a | d → a |
| ba, a | b / a | b → a |

In-degree 0: c. Then b, then d, then a: `"cbda"`.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(k! * total length) | O(k) |
| Better | O(total length of words) | O(k^2) edges at most |
| Optimal | O(total length of words) | O(k^2) edges at most |

## Common pitfalls

- Comparing beyond the first differing letter.
- Missing the prefix case (`"ab"` before `"a"`).
- Leaving out letters that appear but have no edges.

## Similar problems

- Course Schedule II
- Verifying an Alien Dictionary
- Sequence Reconstruction
