An org chart is drawn as a binary tree. How many **levels** of management does the deepest chain have?

Given the `root` of a binary tree, return its maximum depth: the number of nodes on the longest path from the root down to a leaf.

### Examples

**Example 1**
Input: `root = [6, 2, 9, None, None, 7, 12, None, 8]`
Output: `4`
Why: the path 6 → 9 → 7 → 8 has four nodes.

**Example 2**
Input: `root = [1, None, 2]`
Output: `2`

**Example 3**
Input: `root = []`
Output: `0`

### Constraints

- Up to 10⁴ nodes.
