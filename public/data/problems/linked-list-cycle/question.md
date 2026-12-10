A treasure-hunt map is a chain of clues, each pointing to the next. Sometimes a clue points **back** to an earlier one and the hunt never ends.

The list is given as `values` plus `pos`, the index the last node links back to (`-1` for no cycle). Return `True` if the linked list has a cycle.

### Examples

**Example 1**
Input: `values = [3, 2, 0, -4]`, `pos = 1`
Output: `True`

**Example 2**
Input: `values = [1, 2]`, `pos = 0`
Output: `True`

**Example 3**
Input: `values = [6, 7, 8]`, `pos = -1`
Output: `False`

### Constraints

- Up to 10⁴ nodes. `pos` is only used to build the input; your code only sees the head.
