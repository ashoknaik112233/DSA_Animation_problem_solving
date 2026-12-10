A sensor streams readings one at a time, and at any moment the dashboard must show the **median** of all readings so far.

Support `add(x)` and `median()`. `solve(ops, args)` returns `None` for each `add` and the current median (as a float) for each `median`.

### Examples

**Example 1**
Input: `ops = ["add", "add", "median", "add", "median"]`, `args = [[5], [15], [], [1], []]`
Output: `[None, None, 10.0, None, 5.0]`

**Example 2**
Input: `ops = ["add", "median", "add", "median"]`, `args = [[-4], [], [-2], []]`
Output: `[None, -4.0, None, -3.0]`

**Example 3**
Input: `ops = ["add", "add", "add", "add", "median"]`, `args = [[6], [2], [9], [4], []]`
Output: `[None, None, None, None, 5.0]`

### Constraints

- Up to 5·10⁴ calls; `median` is only called after at least one `add`.
