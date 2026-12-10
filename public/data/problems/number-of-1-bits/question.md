A permissions mask is stored as a non-negative integer `n`; each `1` bit is a granted permission. Return how many `1` bits `n` has (its *Hamming weight*).

### Examples

**Example 1**
Input: `n = 11`
Output: `3`
Why: 11 is 1011 in binary.

**Example 2**
Input: `n = 128`
Output: `1`

**Example 3**
Input: `n = 255`
Output: `8`

### Constraints

- `0 ≤ n ≤ 2³¹ - 1`.
