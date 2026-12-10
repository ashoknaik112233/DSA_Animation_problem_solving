A word-game app needs to decide whether a player's guess uses exactly the same tiles as the hidden word, just shuffled.

Given two strings `s` and `t` of lowercase letters, return `True` if `t` can be formed by rearranging **all** the letters of `s` (each letter used exactly as many times as it appears), otherwise return `False`.

### Examples

**Example 1**
Input: `s = "stressed"`, `t = "desserts"`
Output: `True`
Why: both contain three `s`, two `e`, one `t`, one `r` and one `d`.

**Example 2**
Input: `s = "hello"`, `t = "hollo"`
Output: `False`
Why: `t` has two `o` and no `e`.

**Example 3**
Input: `s = "ab"`, `t = "a"`
Output: `False`
Why: different lengths can never be rearrangements of each other.

### Constraints

- Each string has between 1 and 5·10⁴ characters.
- Both strings contain only the letters `a` to `z`.
