## Intuition

A rearrangement of `s1` is any window of length `len(s1)` with **the same letter counts**. Slide that fixed-size window across `s2` and compare counts.

## Brute force idea

For every window of `s2` with length `m = len(s1)`, sort it and compare with sorted `s1`. O(n · m log m).

## Better idea

Keep a count table for the current window: add the entering letter, remove the leaving one, and compare the table with `s1`'s table (26 entries). O(26·n).

## Optimal idea

Also keep `matches`, the number of letters whose counts currently agree. Each slide changes two counts and updates `matches` in O(1); the answer is found when `matches == 26`. O(n).

## Dry run

Better solution on `s1 = "tea"`, `s2 = "bratealy"` (window length 3):

| window | counts equal? |
|---|---|
| bra | no |
| rat | no |
| ate | **yes** → `True` |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * m log m) | O(m) |
| Better | O(26 * n) | O(26) |
| Optimal | O(n) | O(26) |

## Common pitfalls

- Forgetting that `s1` can be longer than `s2`.
- Comparing only the set of letters, not their counts (`aab` vs `abb`).
- Updating `matches` incorrectly when a count moves away from equality.

## Similar problems

- Find All Anagrams in a String
- Minimum Window Substring
- Valid Anagram
