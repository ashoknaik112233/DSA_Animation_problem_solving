A judge has a list of race times and wants the time that ranks **k-th best** when sorted from largest to smallest.

Given `nums` and `k`, return the k-th largest value in sorted order (not the k-th distinct value). Try to beat sorting.

### Examples

**Example 1**
Input: `nums = [7, 2, 9, 4, 9, 1]`, `k = 2`
Output: `9`
Why: sorted descending `[9, 9, 7, 4, 2, 1]`.

**Example 2**
Input: `nums = [5, 3, 8, 6]`, `k = 4`
Output: `3`

**Example 3**
Input: `nums = [-1]`, `k = 1`
Output: `-1`

### Constraints

- Up to 10⁵ numbers between -10⁴ and 10⁴; `1 ≤ k ≤ len(nums)`.
