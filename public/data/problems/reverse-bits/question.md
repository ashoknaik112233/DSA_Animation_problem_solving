A sensor sends 32-bit numbers with the bits in the wrong order. Given an unsigned 32-bit integer `n`, return the number you get by **reversing its 32 bits** (bit 0 becomes bit 31, and so on).

### Examples

**Example 1**
Input: `n = 1`
Output: `2147483648`
Why: bit 0 moves to bit 31.

**Example 2**
Input: `n = 6`
Output: `1610612736`
Why: bits 1 and 2 move to bits 30 and 29.

**Example 3**
Input: `n = 0`
Output: `0`

### Constraints

- `0 ≤ n < 2³²`.
