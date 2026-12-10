A browser keeps a small cache of recently opened pages. When it is full and a new page arrives, it throws away the page that was used **least recently**.

Build a cache with a fixed `capacity` supporting `get(key)` (return the value or `-1`) and `put(key, value)`, both in O(1). Reading or writing a key makes it the most recently used. `solve(capacity, ops, args)` returns the result of each operation (`None` for `put`).

### Examples

**Example 1**
Input: `capacity = 2`, `ops = ["put", "put", "get", "put", "get", "get"]`, `args = [[1, 10], [2, 20], [1], [3, 30], [2], [3]]`
Output: `[None, None, 10, None, -1, 30]`
Why: reading key 1 makes key 2 the oldest, so key 2 is evicted by key 3.

**Example 2**
Input: `capacity = 1`, `ops = ["put", "put", "get", "get"]`, `args = [[5, 1], [5, 2], [5], [6]]`
Output: `[None, None, 2, -1]`

**Example 3**
Input: `capacity = 2`, `ops = ["get"]`, `args = [[4]]`
Output: `[-1]`

### Constraints

- Capacity up to 3000; up to 2·10⁵ operations.
