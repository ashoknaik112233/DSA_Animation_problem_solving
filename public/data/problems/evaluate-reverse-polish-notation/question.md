An old desk calculator takes its input in **postfix** order: numbers first, then the operator that combines the two most recent results.

Given the tokens of such an expression, return its value. Operators are `+`, `-`, `*` and `/`; division truncates toward zero. The expression is always valid and never divides by zero.

### Examples

**Example 1**
Input: `tokens = ["3", "5", "+", "2", "*"]`
Output: `16`
Why: `(3 + 5) * 2`.

**Example 2**
Input: `tokens = ["7", "-3", "/"]`
Output: `-2`
Why: `7 / -3 = -2.33…`, truncated toward zero.

**Example 3**
Input: `tokens = ["4", "13", "5", "/", "+"]`
Output: `6`

### Constraints

- Up to 10⁴ tokens; numbers are between -200 and 200 and every intermediate value fits in 32 bits.
