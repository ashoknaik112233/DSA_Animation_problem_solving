A card dealer wants to deal from both ends of a deck alternately: first card, last card, second card, second-to-last card, and so on.

Given the `head` of a linked list `L0 → L1 → … → Ln`, rearrange the nodes **in place** into `L0 → Ln → L1 → Ln-1 → L2 → …` and return the head.

### Examples

**Example 1**
Input: `head = [1, 2, 3, 4, 5]`
Output: `[1, 5, 2, 4, 3]`

**Example 2**
Input: `head = [10, 20, 30, 40]`
Output: `[10, 40, 20, 30]`

**Example 3**
Input: `head = [8]`
Output: `[8]`

### Constraints

- Between 1 and 5·10⁴ nodes; values between 1 and 1000. Only the links may change, not the values.
