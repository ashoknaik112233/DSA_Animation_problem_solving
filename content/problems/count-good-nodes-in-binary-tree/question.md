On a hiking trail shaped like a tree, a viewpoint is **good** if it is at least as high as every point on the trail from the start to it.

Given the `root` of a binary tree, return the number of good nodes: nodes whose value is `≥` every value on the path from the root to them.

### Examples

**Example 1**
Input: `root = [3, 1, 4, 3, None, 1, 5]`
Output: `4`
Why: 3 (root), 3 (path 3,1,3), 4 and 5 are good.

**Example 2**
Input: `root = [3, 3, None, 4, 2]`
Output: `3`

**Example 3**
Input: `root = [1]`
Output: `1`

### Constraints

- Up to 10⁵ nodes with values between -10⁴ and 10⁴.
