A sign painter can repaint at most `k` letters on a banner. They want the longest stretch of the banner showing one single repeated letter.

Given an uppercase string `s` and an integer `k`, return the length of the longest substring that can be turned into **one repeated letter** by changing at most `k` characters.

### Examples

**Example 1**
Input: `s = "ABBCB"`, `k = 1`
Output: `4`
Why: change the `C` to `B` to get `BBBB` from index 1 to 4.

**Example 2**
Input: `s = "AAAB"`, `k = 0`
Output: `3`

**Example 3**
Input: `s = "XYZ"`, `k = 2`
Output: `3`
Why: repaint two letters and all three match.

### Constraints

- `s` has between 1 and 10⁵ uppercase letters.
- `0 ≤ k ≤ len(s)`.
