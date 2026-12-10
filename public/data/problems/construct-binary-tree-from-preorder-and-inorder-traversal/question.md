A tree was recorded twice: once **root-first** (pre-order) and once **left-root-right** (in-order). Rebuild the original tree.

Given lists `preorder` and `inorder` of the same tree with **distinct** values, construct the tree and return it (shown level by level).

### Examples

**Example 1**
Input: `preorder = [8, 4, 2, 6, 12, 10]`, `inorder = [2, 4, 6, 8, 10, 12]`
Output: `[8, 4, 12, 2, 6, 10]`

**Example 2**
Input: `preorder = [1, 2]`, `inorder = [2, 1]`
Output: `[1, 2]`

**Example 3**
Input: `preorder = [5]`, `inorder = [5]`
Output: `[5]`

### Constraints

- Up to 3000 nodes with distinct values.
