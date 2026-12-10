A password checker wants to measure the longest stretch of a string in which no character repeats.

Given a string `s`, return the length of the longest **contiguous** piece of `s` whose characters are all different.

### Examples

**Example 1**
Input: `s = "tracker"`
Output: `6`
Why: `"tracke"` uses six different letters; adding the final `r` would repeat one.

**Example 2**
Input: `s = "zzzz"`
Output: `1`
Why: every piece longer than one character contains two `z`s.

**Example 3**
Input: `s = "abba"`
Output: `2`
Why: `"ab"` and `"ba"` both work; `"abb"` and `"bba"` do not.

### Constraints

- `s` has between 0 and 5·10⁴ characters.
- `s` may contain letters, digits, symbols and spaces.
