A playlist is stored as a linked list. The listener wants to delete the song that is `n` places from the **end**.

Given the `head` of a linked list and `n`, remove the `n`-th node from the end and return the head.

### Examples

**Example 1**
Input: `head = [3, 6, 9, 12, 15]`, `n = 2`
Output: `[3, 6, 9, 15]`

**Example 2**
Input: `head = [5]`, `n = 1`
Output: `[]`

**Example 3**
Input: `head = [1, 2]`, `n = 2`
Output: `[2]`
Why: removing the head itself.

### Constraints

- Between 1 and 30 nodes; `1 ≤ n ≤` number of nodes.
