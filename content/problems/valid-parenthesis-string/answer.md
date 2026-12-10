## Intuition

You don't need to decide what each star is. Track the **range** of possible open-bracket counts: `(` raises both ends, `)` lowers both, and `*` widens the range by one each way. The string is valid if 0 is in the range at the end.

## Brute force idea

Try all `3ᵏ` readings of the `k` stars and check each with a counter.

## Better idea

Recursion over `(i, open)` with a memo: a star branches three ways but each state is solved once. O(n²).

## Optimal idea

Keep `lo` and `hi`. For `(`: both +1. For `)`: both -1. For `*`: `lo - 1`, `hi + 1`. If `hi < 0`, fail; clamp `lo` at 0. At the end, require `lo == 0`. O(n), O(1).

## Dry run

Optimal solution on `"*)("`:

| ch | lo | hi |
|---|---|---|
| * | 0 | 1 |
| ) | 0 | 0 |
| ( | 1 | 1 |

`lo = 1` at the end, so the answer is `False`.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(3^k * n) | O(n) |
| Better | O(n^2) | O(n^2) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Letting `lo` go negative (a count can't be below zero).
- Returning `True` as soon as `hi` stays non-negative, without checking `lo == 0` at the end.
- Treating every star as an opening bracket.

## Similar problems

- Valid Parentheses
- Minimum Add to Make Parentheses Valid
- Generate Parentheses
