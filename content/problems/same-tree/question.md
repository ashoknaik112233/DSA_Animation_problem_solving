Two gardeners each pruned a hedge shaped like a binary tree. Did they end up with **exactly the same** shape and labels?

Given the roots `p` and `q` of two binary trees, return `True` if they have the same structure and the same value at every position.

### Examples

**Example 1**
Input: `p = [3, 1, 5]`, `q = [3, 1, 5]`
Output: `True`

**Example 2**
Input: `p = [3, 1]`, `q = [3, None, 1]`
Output: `False`
Why: same values, different shape.

**Example 3**
Input: `p = [2, 4, 6]`, `q = [2, 6, 4]`
Output: `False`

### Constraints

- Each tree has up to 100 nodes.
