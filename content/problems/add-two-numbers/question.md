An old adding machine stores each number as a chain of digits, **least significant digit first** (so `[3, 4, 2]` means 243).

Given two such lists `a` and `b`, return their sum in the same format.

### Examples

**Example 1**
Input: `a = [3, 4, 2]`, `b = [8, 6, 4]`
Output: `[1, 1, 7]`
Why: 243 + 468 = 711.

**Example 2**
Input: `a = [9, 9]`, `b = [1]`
Output: `[0, 0, 1]`
Why: 99 + 1 = 100.

**Example 3**
Input: `a = [0]`, `b = [0]`
Output: `[0]`

### Constraints

- Each list has between 1 and 100 digits and no leading zeros (except the number 0 itself).
