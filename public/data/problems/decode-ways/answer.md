## Intuition

Reading from position `i`, the next letter uses either **one digit** (if it is not `0`) or **two digits** (if they form 10–26). The number of decodings from `i` is the sum of the counts for those two choices.

## Brute force idea

Recursion: `ways(i) = ways(i + 1) [if s[i] != '0'] + ways(i + 2) [if s[i:i+2] is 10–26]`. Exponential, like Fibonacci.

## Better idea

The same recursion with a memo: O(n) time and memory.

## Optimal idea

Loop from the end with two variables holding `ways(i + 1)` and `ways(i + 2)`. O(n) time, O(1) memory.

## Dry run

Optimal solution on `"1213"` (from the end):

| i | digit | one-digit | two-digit | ways(i) |
|---|---|---|---|---|
| 4 | – | – | – | 1 |
| 3 | 3 | 1 | – | 1 |
| 2 | 1 | 1 | 13 → 1 | 2 |
| 1 | 2 | 2 | 21 → 1 | 3 |
| 0 | 1 | 3 | 12 → 2 | 5 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2^n) | O(n) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Allowing a group that starts with `0`.
- Accepting 27–99 as two-digit letters.
- Returning 1 for an empty string that came from a leading zero.

## Similar problems

- Decode Ways II
- Climbing Stairs
- Number of Ways to Separate Numbers
