Price tags on a shelf are already ordered from cheapest to most expensive. A shopper wants exactly two items whose prices add up to their budget.

Given a list `numbers` sorted in non-decreasing order and an integer `target`, return the **1-based** positions `[i, j]` (with `i < j`) of the two values that add up to `target`. Exactly one answer exists. Use only O(1) extra space.

### Examples

**Example 1**
Input: `numbers = [1, 3, 4, 6, 8, 11, 15]`, `target = 14`
Output: `[2, 6]`
Why: `3 + 11 = 14`, at 1-based positions 2 and 6.

**Example 2**
Input: `numbers = [-4, 0, 5]`, `target = 1`
Output: `[1, 3]`

**Example 3**
Input: `numbers = [2, 2, 7]`, `target = 4`
Output: `[1, 2]`

### Constraints

- Between 2 and 3·10⁴ numbers, each between -1000 and 1000.
- Exactly one valid pair exists.
