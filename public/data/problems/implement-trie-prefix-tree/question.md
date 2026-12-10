A search box needs to know, as you type, whether a word is in its dictionary and whether **any** word starts with what you typed so far.

Build a structure with `insert(word)`, `search(word)` (is this exact word stored?) and `startsWith(prefix)` (does any stored word start with it?). `solve(ops, args)` runs the operations and returns `None` for `insert` and `True`/`False` for the queries.

### Examples

**Example 1**
Input: `ops = ["insert", "search", "search", "startsWith", "insert", "search"]`, `args = ["plan", "plan", "pla", "pla", "pla", "pla"]`
Output: `[None, True, False, True, None, True]`

**Example 2**
Input: `ops = ["insert", "startsWith", "search"]`, `args = ["moon", "moose", "mo"]`
Output: `[None, False, False]`

**Example 3**
Input: `ops = ["search"]`, `args = ["a"]`
Output: `[False]`

### Constraints

- Words have 1 to 2000 lowercase letters; up to 3·10⁴ operations.
