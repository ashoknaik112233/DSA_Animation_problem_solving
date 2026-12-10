Same setting as Course Schedule: `numCourses` courses and pairs `[a, b]` meaning `b` must come before `a`.

Return an order in which all courses can be taken, or an empty list if that is impossible. (Our examples are chosen so that only one order is valid.)

### Examples

**Example 1**
Input: `numCourses = 4`, `prerequisites = [[1,0],[2,0],[3,1],[3,2],[2,1]]`
Output: `[0, 1, 2, 3]`

**Example 2**
Input: `numCourses = 2`, `prerequisites = [[0,1],[1,0]]`
Output: `[]`

**Example 3**
Input: `numCourses = 1`, `prerequisites = []`
Output: `[0]`

### Constraints

- Up to 2000 courses; prerequisite pairs are distinct.
