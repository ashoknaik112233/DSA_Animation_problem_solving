An alien language uses lowercase English letters in an unknown order. You are given a list of `words` that is **sorted** in that alien order.

Return a string with the letters in their alien order, or `""` if the list cannot be sorted under any order. (Our examples are chosen so the order is unique.)

### Examples

**Example 1**
Input: `words = ["cc","cb","cd","bd","ba","a"]`
Output: `"cbda"`
Why: cc < cb gives c before b; cb < cd gives b before d; bd < ba gives d before a.

**Example 2**
Input: `words = ["ab","a"]`
Output: `""`
Why: a word cannot come before its own prefix.

**Example 3**
Input: `words = ["q","r"]`
Output: `"qr"`

### Constraints

- Up to 100 words of up to 100 lowercase letters.
