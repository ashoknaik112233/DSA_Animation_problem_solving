A word game asks whether a scrambled version of a short word is hidden, as one unbroken piece, inside a longer word.

Given strings `s1` and `s2`, return `True` if some **rearrangement** of `s1` appears as a contiguous substring of `s2`, else `False`.

### Examples

**Example 1**
Input: `s1 = "tea"`, `s2 = "bratealy"`
Output: `True`
Why: `"ate"` (indices 3–5) is a rearrangement of `"tea"`.

**Example 2**
Input: `s1 = "ab"`, `s2 = "axxb"`
Output: `False`

**Example 3**
Input: `s1 = "aab"`, `s2 = "cbaa"`
Output: `True`

### Constraints

- Both strings have between 1 and 10⁴ lowercase letters.
