A game keeps a stack of score cards and often needs the **lowest** card in the stack without digging through it.

Build a stack that supports `push(x)`, `pop()`, `top()` and `getMin()`, each in O(1) time. `solve(ops, vals)` runs the operations in order (`vals[i]` holds the argument of `ops[i]`, or is empty) and returns a list with the result of each operation: the value for `top` and `getMin`, and `None` for `push` and `pop`.

### Examples

**Example 1**
Input: `ops = ["push", "push", "push", "getMin", "pop", "getMin", "top"]`, `vals = [[4], [1], [6], [], [], [], []]`
Output: `[None, None, None, 1, None, 1, 1]`

**Example 2**
Input: `ops = ["push", "push", "getMin", "pop", "getMin"]`, `vals = [[-2], [-5], [], [], []]`
Output: `[None, None, -5, None, -2]`

**Example 3**
Input: `ops = ["push", "top", "getMin"]`, `vals = [[9], [], []]`
Output: `[None, 9, 9]`

### Constraints

- Up to 3·10⁴ operations; `pop`, `top` and `getMin` are only called on a non-empty stack.
