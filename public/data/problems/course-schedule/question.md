A degree has `numCourses` courses, numbered `0` to `numCourses - 1`. Each pair `[a, b]` in `prerequisites` means course `b` must be finished before course `a`.

Return `True` if a student can finish every course, and `False` if the requirements go round in a circle.

### Examples

**Example 1**
Input: `numCourses = 4`, `prerequisites = [[1,0],[2,1],[3,2]]`
Output: `True`

**Example 2**
Input: `numCourses = 3`, `prerequisites = [[0,1],[1,2],[2,0]]`
Output: `False`
Why: 0 needs 1, 1 needs 2, and 2 needs 0.

**Example 3**
Input: `numCourses = 2`, `prerequisites = []`
Output: `True`

### Constraints

- Up to 2000 courses and 5000 distinct prerequisite pairs.
