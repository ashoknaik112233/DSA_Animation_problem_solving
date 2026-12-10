A detective scans a long log line for the **shortest stretch** that mentions every clue letter they care about.

Given strings `s` and `t`, return the shortest substring of `s` that contains every character of `t`, **counting repeats** (if `t` has two `a`s, the window needs at least two). If there is none, return `""`. The answer is unique for our inputs.

### Examples

**Example 1**
Input: `s = "XADOBECODEBANC"`, `t = "ABC"`
Output: `"BANC"`

**Example 2**
Input: `s = "aab"`, `t = "aa"`
Output: `"aa"`

**Example 3**
Input: `s = "kite"`, `t = "z"`
Output: `""`

### Constraints

- Both strings have between 1 and 10⁵ letters (upper or lower case).
