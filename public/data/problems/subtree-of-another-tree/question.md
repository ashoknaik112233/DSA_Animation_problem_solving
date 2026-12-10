A big catalogue tree may contain a smaller catalogue as one of its **complete branches**.

Given the roots `root` and `sub`, return `True` if some node of `root` is the top of a subtree that is identical to `sub` (same shape, same values, and the branch continues all the way down to the leaves).

### Examples

**Example 1**
Input: `root = [3, 4, 5, 1, 2]`, `sub = [4, 1, 2]`
Output: `True`

**Example 2**
Input: `root = [3, 4, 5, 1, 2, None, None, None, None, 0]`, `sub = [4, 1, 2]`
Output: `False`
Why: node 4's branch also contains a 0, so it is not identical.

**Example 3**
Input: `root = [12]`, `sub = [2]`
Output: `False`

### Constraints

- `root` has up to 2000 nodes, `sub` up to 1000.
