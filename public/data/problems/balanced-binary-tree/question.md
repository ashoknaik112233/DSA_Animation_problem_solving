A mobile hangs from the ceiling as a binary tree. It only hangs straight if, at **every** joint, the two sides differ in depth by at most one.

Given the `root` of a binary tree, return `True` if for every node the heights of its left and right subtrees differ by at most 1.

### Examples

**Example 1**
Input: `root = [4, 2, 6, 1, 3, None, 7]`
Output: `True`

**Example 2**
Input: `root = [1, 2, 3, 4, None, None, None, 5]`
Output: `False`
Why: at node 2 the left side has height 2 and the right side height 0.

**Example 3**
Input: `root = []`
Output: `True`

### Constraints

- Up to 5000 nodes.
