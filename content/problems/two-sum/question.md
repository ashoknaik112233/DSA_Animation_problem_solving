A cashier wants to know which two items on a receipt add up to exactly the voucher amount a customer is holding.

You get a list of integers `nums` and an integer `target`. Find the **positions** of two different entries whose values add up to `target` and return them as a list of two indices.

Every input is built so that exactly one such pair exists. You may not use the same position twice, and the two indices can be returned in either order.

### Examples

**Example 1**
Input: `nums = [10, 3, 17, 8, 1, 14, 21, 6]`, `target = 7`
Output: `[4, 7]`
Why: `1 + 6 = 7`; the pair sits near the end, so a pair-by-pair search works hard to find it.

**Example 2**
Input: `nums = [4, 9, 1, 6]`, `target = 7`
Output: `[2, 3]`
Why: `nums[2] + nums[3]` is `1 + 6 = 7`.

**Example 3**
Input: `nums = [-3, 4, 3, 90]`, `target = 0`
Output: `[0, 2]`
Why: negative values count too: `-3 + 3 = 0`.

### Constraints

- The list holds between 2 and 10⁴ numbers.
- Each number, and the target, lies between -10⁹ and 10⁹.
- There is exactly one valid pair.
