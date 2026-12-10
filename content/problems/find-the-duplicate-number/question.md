A cloakroom hands out `n + 1` tickets numbered from 1 to `n`, so at least one number was printed twice. In fact **exactly one** number repeats (possibly several times).

Given `nums`, return the repeated number without modifying the list and using only O(1) extra space.

### Examples

**Example 1**
Input: `nums = [2, 5, 1, 4, 3, 5]`
Output: `5`

**Example 2**
Input: `nums = [1, 1]`
Output: `1`

**Example 3**
Input: `nums = [3, 3, 3, 1]`
Output: `3`

### Constraints

- `len(nums) = n + 1` with `1 ≤ n ≤ 10⁵`; every value is between 1 and `n`.
