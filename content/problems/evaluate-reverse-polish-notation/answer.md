## Intuition

Every operator applies to the **two most recent** values that are not used yet. "Most recent first" is a stack: push numbers, and for an operator pop two, combine, push the result.

## Brute force idea

Repeatedly find the first operator in the list, replace it and the two numbers before it with their result, and start again. Each pass is O(n) and there are O(n) passes: O(n²).

## Better idea

Read from the **end**: the last token is the root operator. Recursively evaluate its right operand, then its left operand. One pass over the tokens, O(n), but recursion depth can reach O(n).

## Optimal idea

One left-to-right loop with a stack of numbers. O(n) time, O(n) space, no recursion.

## Dry run

Optimal solution on `["3", "5", "+", "2", "*"]`:

| token | stack after |
|---|---|
| 3 | 3 |
| 5 | 3 5 |
| + | 8 |
| 2 | 8 2 |
| * | 16 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(n) |
| Better | O(n) | O(n) recursion depth |
| Optimal | O(n) | O(n) |

## Common pitfalls

- Swapping operands: for `-` and `/` the first popped value is the **right** operand.
- Using `//`, which floors (`-7 // 3 = -3`) instead of truncating toward zero.
- Treating negative numbers like `"-3"` as the minus operator.

## Similar problems

- Basic Calculator
- Basic Calculator II
- Expression Add Operators
