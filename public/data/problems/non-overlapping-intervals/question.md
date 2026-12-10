A projector is booked for several talks `intervals`. Remove as **few** talks as possible so the remaining ones don't overlap. Talks that only touch (one ends when the next starts) are fine.

Return the number of talks to remove.

### Examples

**Example 1**
Input: `intervals = [[1,4],[2,3],[3,5],[6,7]]`
Output: `1`
Why: remove [1,4].

**Example 2**
Input: `intervals = [[1,2],[1,2],[1,2]]`
Output: `2`

**Example 3**
Input: `intervals = [[1,2],[3,4]]`
Output: `0`

### Constraints

- Up to 10⁵ intervals.
