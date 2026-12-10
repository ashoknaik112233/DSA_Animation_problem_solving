A backup tool must save a binary tree as **plain text** and later rebuild exactly the same tree from that text.

Design `serialize(root) → str` and `deserialize(text) → root`. `solve(root)` serialises the tree, deserialises the text, and returns the rebuilt tree (shown level by level). Any encoding you like is allowed.

### Examples

**Example 1**
Input: `root = [5, 2, 9, None, None, 7, 11]`
Output: `[5, 2, 9, None, None, 7, 11]`

**Example 2**
Input: `root = [-1, None, -2]`
Output: `[-1, None, -2]`

**Example 3**
Input: `root = []`
Output: `[]`

### Constraints

- Up to 10⁴ nodes with values between -1000 and 1000.
