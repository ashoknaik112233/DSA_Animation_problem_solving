A calendar holds non-overlapping bookings `intervals`, sorted by start. A new booking `newInterval` arrives; merge it in so the calendar stays sorted and non-overlapping.

Return the updated list.

### Examples

**Example 1**
Input: `intervals = [[1,2],[4,5],[8,10]]`, `newInterval = [3,6]`
Output: `[[1,2],[3,6],[8,10]]`

**Example 2**
Input: `intervals = []`, `newInterval = [4,7]`
Output: `[[4,7]]`

**Example 3**
Input: `intervals = [[1,5]]`, `newInterval = [2,3]`
Output: `[[1,5]]`

### Constraints

- Up to 10⁴ intervals; endpoints between 0 and 10⁵.
