A team scores each member by multiplying together the ratings of *everyone else* on the team.

Given a list of integers `nums`, return a list `answer` of the same length where `answer[i]` is the product of every element of `nums` **except** `nums[i]`. Do it in O(n) time and without using division.

### Examples

**Example 1**
Input: `nums = [2, 3, 5, 4]`
Output: `[60, 40, 24, 30]`
Why: for position 0 we multiply `3 · 5 · 4 = 60`, for position 1 `2 · 5 · 4 = 40`, and so on.

**Example 2**
Input: `nums = [3, -2, 0, 1, 5]`
Output: `[0, 0, -30, 0, 0]`
Why: every product that includes the `0` is zero; only position 2 skips it.

**Example 3**
Input: `nums = [1, 6, 2]`
Output: `[12, 2, 6]`

### Constraints

- The list holds between 2 and 10⁵ numbers, each between -30 and 30.
- Every prefix and suffix product fits in a 32-bit integer.
- Division is not allowed. Bonus: use only O(1) extra space besides the output.
