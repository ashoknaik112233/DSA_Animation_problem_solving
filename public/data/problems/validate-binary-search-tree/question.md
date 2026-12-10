A phone book is stored as a binary **search** tree: every name on the left of an entry comes before it, and every name on the right comes after it, all the way down.

Given the `root` of a binary tree, return `True` if it is a valid binary search tree: for every node, all values in its left subtree are **strictly smaller** and all values in its right subtree are **strictly larger**.

### Examples

**Example 1**
Input: `root = [5, 2, 8, 1, 4]`
Output: `True`

**Example 2**
Input: `root = [5, 2, 8, 1, 6]`
Output: `False`
Why: 6 is in 5's left subtree but is larger than 5.

**Example 3**
Input: `root = [3, 3]`
Output: `False`
Why: equal values are not allowed.

### Constraints

- Up to 10⁴ nodes with values within 32-bit integers.
