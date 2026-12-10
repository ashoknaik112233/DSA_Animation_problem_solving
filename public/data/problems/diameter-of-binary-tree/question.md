A network of cables forms a binary tree. Engineers want the **longest cable run** between any two endpoints.

Given the `root` of a binary tree, return the length of its diameter: the number of **edges** on the longest path between any two nodes. The path does not need to pass through the root.

### Examples

**Example 1**
Input: `root = [1, 2, 3, 4, 5]`
Output: `3`
Why: 4 → 2 → 1 → 3 (or 5 → 2 → 1 → 3).

**Example 2**
Input: `root = [1, 2, None, 3, 4, 5, None, None, 6]`
Output: `4`
Why: 5 → 3 → 2 → 4 → 6 avoids the root.

**Example 3**
Input: `root = [7]`
Output: `0`

### Constraints

- Between 1 and 10⁴ nodes.
