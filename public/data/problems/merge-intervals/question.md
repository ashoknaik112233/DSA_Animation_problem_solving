A meeting room's bookings `intervals` may overlap. Combine all overlapping bookings and return the resulting non-overlapping intervals, sorted by start. Intervals that touch (like `[1, 4]` and `[4, 5]`) count as overlapping.

### Examples

**Example 1**
Input: `intervals = [[5,7],[1,4],[2,3],[6,9]]`
Output: `[[1,4],[5,9]]`

**Example 2**
Input: `intervals = [[1,4],[4,5]]`
Output: `[[1,5]]`

**Example 3**
Input: `intervals = [[2,2]]`
Output: `[[2,2]]`

### Constraints

- Up to 10⁴ intervals; endpoints between 0 and 10⁴.
