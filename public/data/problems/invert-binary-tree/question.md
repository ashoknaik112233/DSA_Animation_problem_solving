A designer drew a family tree and now needs its **mirror image**, as if seen in a mirror placed on the right.

Given the `root` of a binary tree, swap the left and right child of every node and return the root. Trees are written level by level, with `None` for missing children.

### Examples

**Example 1**
Input: `root = [5, 3, 8, 1, 4, 7, 9]`
Output: `[5, 8, 3, 9, 7, 4, 1]`

**Example 2**
Input: `root = [2, 1]`
Output: `[2, None, 1]`

**Example 3**
Input: `root = []`
Output: `[]`

### Constraints

- Up to 100 nodes with values between -100 and 100.
