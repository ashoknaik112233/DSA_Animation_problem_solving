Same stepping stones: from stone `i` you can jump up to `nums[i]` stones forward. The last stone is always reachable.

Return the **fewest jumps** needed to reach the last stone.

### Examples

**Example 1**
Input: `nums = [2, 1, 2, 1, 3, 1]`
Output: `3`
Why: 0 → 2 → 4 → 5.

**Example 2**
Input: `nums = [0]`
Output: `0`

**Example 3**
Input: `nums = [4, 1, 1, 1, 1]`
Output: `1`

### Constraints

- Up to 10⁴ stones; the last stone is reachable.
