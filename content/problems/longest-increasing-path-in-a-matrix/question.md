A hiker on a grid of altitudes moves up, down, left or right, always to a **strictly higher** cell. What is the longest walk possible?

Given `matrix`, return the number of cells in the longest strictly increasing path.

### Examples

**Example 1**
Input: `matrix = [[1,2,3],[6,5,4],[7,8,9]]`
Output: `9`
Why: the path snakes 1 → 2 → … → 9.

**Example 2**
Input: `matrix = [[7]]`
Output: `1`

**Example 3**
Input: `matrix = [[3,1],[3,4]]`
Output: `2`

### Constraints

- The grid is at most 200 × 200.
