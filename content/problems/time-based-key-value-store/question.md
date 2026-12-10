A settings service remembers every value a key has ever had, with the time it was set, so you can ask what the value **was** at any moment.

Support `set(key, value, timestamp)` and `get(key, timestamp)`, where `get` returns the value set for `key` at the **largest timestamp ≤ the given one**, or `""` if there is none. Timestamps for `set` always increase.

`solve(ops, args)` runs the operations and returns, for each, `None` for `set` or the string returned by `get`.

### Examples

**Example 1**
Input: `ops = ["set", "get", "set", "get", "get"]`, `args = [["mode", "dark", 2], ["mode", 3], ["mode", "light", 6], ["mode", 5], ["mode", 9]]`
Output: `[None, "dark", None, "dark", "light"]`

**Example 2**
Input: `ops = ["set", "get"]`, `args = [["size", "L", 10], ["size", 4]]`
Output: `[None, ""]`
Why: nothing was set before time 4.

**Example 3**
Input: `ops = ["get"]`, `args = [["x", 1]]`
Output: `[""]`

### Constraints

- Up to 2·10⁵ operations; timestamps are positive and strictly increasing across `set` calls.
