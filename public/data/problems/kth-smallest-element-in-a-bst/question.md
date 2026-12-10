A leaderboard is stored as a binary search tree of scores. Find the score that ranks **k-th from the bottom**.

Given the `root` of a BST and an integer `k` (1-indexed), return the k-th smallest value in the tree.

### Examples

**Example 1**
Input: `root = [6, 3, 9, 2, 4, None, 11, 1]`, `k = 3`
Output: `3`

**Example 2**
Input: `root = [6, 3, 9, 2, 4, None, 11, 1]`, `k = 7`
Output: `11`

**Example 3**
Input: `root = [4]`, `k = 1`
Output: `4`

### Constraints

- Up to 10⁴ nodes; `1 ≤ k ≤` number of nodes.
