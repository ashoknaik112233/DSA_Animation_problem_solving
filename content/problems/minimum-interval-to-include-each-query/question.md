Radio towers cover stretches of road given as `intervals` `[left, right]` (inclusive). The size of a stretch is `right - left + 1`. For each position in `queries`, find the **smallest** stretch that covers it.

Return the sizes in query order, using `-1` for positions no stretch covers.

### Examples

**Example 1**
Input: `intervals = [[2,5],[1,8],[6,7]]`, `queries = [3,6,9,1]`
Output: `[4,2,-1,8]`

**Example 2**
Input: `intervals = [[5,5]]`, `queries = [5]`
Output: `[1]`

**Example 3**
Input: `intervals = [[1,2]]`, `queries = [3]`
Output: `[-1]`

### Constraints

- Up to 10⁵ intervals and 10⁵ queries.
