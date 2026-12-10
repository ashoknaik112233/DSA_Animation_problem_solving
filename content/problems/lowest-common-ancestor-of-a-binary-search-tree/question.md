In a binary **search** tree of room numbers (smaller to the left, larger to the right), find the deepest room that is an ancestor of two given rooms. A room counts as its own ancestor.

Given the `root` and two values `p` and `q` that exist in the tree, return the value of their lowest common ancestor.

### Examples

**Example 1**
Input: `root = [8, 3, 12, 1, 6, 10, 15, None, None, 4, 7]`, `p = 4`, `q = 7`
Output: `6`

**Example 2**
Input: `root = [8, 3, 12, 1, 6, 10, 15, None, None, 4, 7]`, `p = 4`, `q = 15`
Output: `8`

**Example 3**
Input: `root = [2, 1]`, `p = 2`, `q = 1`
Output: `2`
Why: a node can be its own ancestor.

### Constraints

- Between 2 and 10⁵ nodes with distinct values; `p` and `q` are different and both exist.
