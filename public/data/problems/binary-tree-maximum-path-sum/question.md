A mountain trail map is a binary tree where each junction has a score (it can be negative). A hike may start and end at **any** two junctions, but never visits a junction twice.

Given the `root`, return the largest possible sum of junction scores along any path. A path has at least one node and need not pass through the root.

### Examples

**Example 1**
Input: `root = [2, -1, 3]`
Output: `5`
Why: path 2 → 3.

**Example 2**
Input: `root = [-8, 9, 20, None, None, 15, 7]`
Output: `42`
Why: path 15 → 20 → 7.

**Example 3**
Input: `root = [-3]`
Output: `-3`

### Constraints

- Up to 3·10⁴ nodes with values between -1000 and 1000.
