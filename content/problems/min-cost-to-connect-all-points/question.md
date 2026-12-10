Engineers must lay cable between `n` sensors on a field so that every sensor is connected (directly or through others). Cable between `[x1, y1]` and `[x2, y2]` costs their **Manhattan distance** `|x1 - x2| + |y1 - y2|`.

Given the `points`, return the minimum total cost.

### Examples

**Example 1**
Input: `points = [[0,0],[1,4],[5,1],[6,6]]`
Output: `17`
Why: connect (0,0)–(1,4) for 5, (0,0)–(5,1) for 6 and (5,1)–(6,6) for 6.

**Example 2**
Input: `points = [[3,3]]`
Output: `0`

**Example 3**
Input: `points = [[0,0],[0,3],[4,0]]`
Output: `7`

### Constraints

- Up to 1000 distinct points with coordinates between -10⁶ and 10⁶.
