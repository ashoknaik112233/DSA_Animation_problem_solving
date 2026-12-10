Reverse the digits of a signed 32-bit integer `x`, keeping its sign. If the reversed number falls outside the 32-bit range `[-2³¹, 2³¹ - 1]`, return `0`.

### Examples

**Example 1**
Input: `x = 1200`
Output: `21`

**Example 2**
Input: `x = -345`
Output: `-543`

**Example 3**
Input: `x = 2147483647`
Output: `0`
Why: 7463847412 is too big for 32 bits.

### Constraints

- `-2³¹ ≤ x ≤ 2³¹ - 1`.
