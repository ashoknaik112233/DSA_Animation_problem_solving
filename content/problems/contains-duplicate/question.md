An event organiser is checking a stack of badge numbers and wants to know whether any badge was printed twice.

Given a list of integers `nums`, return `True` if at least one value occurs more than once, and `False` if every value is unique.

### Examples

**Example 1**
Input: `nums = [8, 3, 5, 1, 9, 5]`
Output: `True`
Why: `5` shows up at positions 2 and 5.

**Example 2**
Input: `nums = [2, 7, 4, 6]`
Output: `False`
Why: all four badges are different.

**Example 3**
Input: `nums = [0, -1, 0]`
Output: `True`
Why: `0` repeats; negative numbers are allowed.

### Constraints

- The list holds between 1 and 10⁵ numbers.
- Each number lies between -10⁹ and 10⁹.
