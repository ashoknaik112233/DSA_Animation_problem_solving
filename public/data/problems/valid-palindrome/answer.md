## Intuition

A palindrome mirrors around its centre: the first useful character must equal the last, the second the second-last, and so on. The only twist is that some characters (spaces, punctuation) do not count and capital letters equal their lowercase forms.

## Brute force idea

Build the cleaned string explicitly, build a reversed copy of it, and compare the two character by character. O(n) time, but it allocates two extra strings of size n.

## Better idea

Build the cleaned list once, then compare it from both ends with two pointers moving inward. This removes the reversed copy and stops at the first mismatch. Time is still O(n); the improvement is in memory (one copy instead of two) and early exit. There is no asymptotically faster algorithm – every character may need to be read – so the levels here differ in space and in wasted work.

## Optimal idea

Skip the cleaned copy altogether: run the two pointers over the original string, moving each pointer past characters that are not letters or digits, and compare lowercase forms. O(n) time and O(1) extra space.

## Dry run

Optimal solution on `s = "Top spot?"`:

| left | right | s[left] | s[right] | action |
|---|---|---|---|---|
| 0 | 8 | T | ? | `?` is skipped → right = 7 |
| 0 | 7 | T | t | equal (ignoring case) → move both |
| 1 | 6 | o | o | equal → move both |
| 2 | 5 | p | p | equal → move both |
| 3 | 4 | (space) | s | space skipped → left = 4 |
| 4 | 4 | – | – | pointers met → `True` |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) | O(n) – cleaned copy + reversed copy |
| Better | O(n) | O(n) – cleaned copy |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Forgetting digits: `"1a1"` is a palindrome.
- Skipping characters without re-checking `left < right`, which can run a pointer off the end.
- Comparing `"A"` with `"a"` without lowercasing.

## Similar problems

- Valid Palindrome II
- Palindrome Number
- Longest Palindromic Substring
- Palindrome Linked List
