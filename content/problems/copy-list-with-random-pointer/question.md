Every node in a chain of clues points to the **next** clue and also to one **random** earlier or later clue (or none). You must hand over a complete, independent copy of the chain.

Each node is given as `[val, random_index]` (index of the node its random pointer targets, or `None`). Build a **deep copy** of the list (new nodes only) and return its head. The result is shown in the same `[val, random_index]` format.

### Examples

**Example 1**
Input: `nodes = [[5, None], [9, 0], [2, 3], [7, 1]]`
Output: `[[5, None], [9, 0], [2, 3], [7, 1]]`

**Example 2**
Input: `nodes = [[4, 1], [6, 1]]`
Output: `[[4, 1], [6, 1]]`
Why: the second node's random pointer points to itself.

**Example 3**
Input: `nodes = []`
Output: `[]`

### Constraints

- Up to 1000 nodes with values between -10⁴ and 10⁴.
