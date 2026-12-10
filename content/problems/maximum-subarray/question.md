A shop owner has a log of daily gains and losses and wants the best run of consecutive days to show investors.

Given a list of integers `nums`, find the **contiguous**, non-empty slice whose values add up to the largest total, and return that total.

### Examples

**Example 1**
Input: `nums = [3, -4, 5, -1, 2, -6, 4]`
Output: `6`
Why: the slice `[5, -1, 2]` sums to 6; no other slice does better.

**Example 2**
Input: `nums = [-8, -3, -5]`
Output: `-3`
Why: every day is a loss, so the best slice is the single smallest loss.

**Example 3**
Input: `nums = [2, 2, -1, 3]`
Output: `6`
Why: taking all four days is best, even though one day is negative.

### Constraints

- The list holds between 1 and 10⁵ numbers.
- Each number lies between -10⁴ and 10⁴.
