A weather station reports, for every stretch of `k` consecutive hours, the highest temperature seen in that stretch.

Given a list `nums` and a window size `k`, slide a window of size `k` from the left end to the right end one step at a time and return the **maximum of each window**, in order.

### Examples

**Example 1**
Input: `nums = [2, 6, -1, 3, 1, 4, 5, 0]`, `k = 3`
Output: `[6, 6, 3, 4, 5, 5]`

**Example 2**
Input: `nums = [7]`, `k = 1`
Output: `[7]`

**Example 3**
Input: `nums = [9, 8, 7, 6]`, `k = 2`
Output: `[9, 8, 7]`

### Constraints

- Up to 10⁵ numbers, each between -10⁴ and 10⁴.
- `1 ≤ k ≤ len(nums)`.
