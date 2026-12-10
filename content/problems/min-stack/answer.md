## Intuition

The minimum of a stack only changes when we push or pop. If every entry remembers **the minimum of everything below and including it**, the top entry always knows the current minimum.

## Brute force idea

A plain list; `getMin` scans the whole list. Push/pop/top are O(1), `getMin` is O(n).

## Better idea

Keep the stack plus a second list kept **sorted** (insert with binary search). `getMin` reads the first sorted value in O(1), but push and pop must insert/remove in the sorted list: O(n).

## Optimal idea

Push pairs `(x, min(x, current_min))`. `getMin` reads the second value of the top pair. Every operation is O(1).

## Dry run

Optimal solution on Example 1:

| op | stack of (value, min) | result |
|---|---|---|
| push 4 | (4,4) | None |
| push 1 | (4,4) (1,1) | None |
| push 6 | (4,4) (1,1) (6,1) | None |
| getMin | same | 1 |
| pop | (4,4) (1,1) | None |
| getMin | same | 1 |
| top | same | 1 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) for getMin, O(1) otherwise | O(n) |
| Better | O(n) for push/pop, O(1) for top/getMin | O(n) |
| Optimal | O(1) per operation | O(n) |

## Common pitfalls

- Keeping one `min` variable: after popping the minimum you cannot recover the previous one.
- Forgetting duplicates of the minimum value.
- Returning a value for push/pop when the format expects `None`.

## Similar problems

- Max Stack
- Sliding Window Maximum
- Implement Queue using Stacks
