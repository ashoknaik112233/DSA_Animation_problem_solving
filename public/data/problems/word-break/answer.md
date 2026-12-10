## Intuition

`s` can be split if some dictionary word is a **prefix** of it and the rest can be split too. Whether a suffix can be split never changes, so it only needs to be worked out once.

## Brute force idea

Recursion trying every word as the next piece. Exponential when many splits overlap (e.g. `"aaaa…b"`).

## Better idea

The same recursion with a memo on the start index: O(n²) slices at most.

## Optimal idea

Bottom-up: `ok[i]` is true if `s[:i]` can be split. For each `i`, only look back by lengths that some word actually has. O(n · distinct lengths).

## Dry run

Optimal solution on `"sunflower"` (word lengths 2, 3, 4, 6):

| i | prefix | reason | ok |
|---|---|---|---|
| 0 | "" | empty | ✓ |
| 3 | sun | ok[0] + "sun" | ✓ |
| 7 | sunflow | ok[3] + "flow" | ✓ |
| 9 | sunflower | ok[3] + "flower" | ✓ |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | exponential in the worst case | O(n) |
| Better | O(n * W * L) | O(n) |
| Optimal | O(n * distinct lengths * L) | O(n) |

## Common pitfalls

- Greedily taking the longest or shortest word first.
- Forgetting that words may be reused.
- Building a set of words but still scanning the whole list each step.

## Similar problems

- Word Break II
- Concatenated Words
- Decode Ways
