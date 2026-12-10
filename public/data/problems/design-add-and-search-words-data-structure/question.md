A crossword helper stores words and answers queries where some letters are unknown, written as `.` (any single letter).

Support `addWord(word)` and `search(pattern)`, where `search` returns `True` if any stored word matches the pattern letter by letter. `solve(ops, args)` returns `None` for `addWord` and the boolean for `search`.

### Examples

**Example 1**
Input: `ops = ["addWord", "addWord", "search", "search", "search"]`, `args = ["cat", "cut", "c.t", "ca", ".at"]`
Output: `[None, None, True, False, True]`

**Example 2**
Input: `ops = ["addWord", "search"]`, `args = ["sun", "..."]`
Output: `[None, True]`

**Example 3**
Input: `ops = ["addWord", "search"]`, `args = ["sun", "s.ns"]`
Output: `[None, False]`

### Constraints

- Words have 1 to 25 lowercase letters; patterns contain at most 2 dots; up to 10⁴ calls.
