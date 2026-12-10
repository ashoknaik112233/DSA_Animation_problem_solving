## Intuition

Reading left to right, a string is valid when the number of `)` **never exceeds** the number of `(`, and both reach `n` at the end. So at each position we may add `(` if we still have some, and `)` only if it closes something.

## Brute force idea

Generate all `2^(2n)` strings of brackets and keep the ones whose running balance never goes negative and ends at zero. O(2^(2n) · n).

## Better idea

Build strings character by character and **abandon** a prefix as soon as its balance goes negative or it has more than `n` opening brackets. Many invalid strings are never built, but some branches still die at the end.

## Optimal idea

Track `opened` and `closed`. Add `(` while `opened < n`; add `)` while `closed < opened`. Every branch finishes as a valid string, so the work is proportional to the output: O(4ⁿ / √n).

## Dry run

Optimal solution for `n = 2`:

| path | opened | closed | choice |
|---|---|---|---|
| `(` | 1 | 0 | `(` or `)` |
| `((` | 2 | 0 | only `)` → `(())` |
| `()` | 1 | 1 | only `(` → `()()` |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2^(2n) * n) | O(n) per string |
| Better | O(2^(2n)) in the worst case, much less in practice | O(n) recursion depth |
| Optimal | O(4^n / sqrt(n)), proportional to the answer | O(n) recursion depth |

## Common pitfalls

- Allowing `)` when `closed == opened`, which creates invalid prefixes.
- Sharing one mutable list between branches without undoing the change.
- Forgetting the base case length `2n`.

## Similar problems

- Letter Combinations of a Phone Number
- Valid Parentheses
- Remove Invalid Parentheses
