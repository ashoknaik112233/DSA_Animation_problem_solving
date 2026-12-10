A delivery drone at the origin `(0, 0)` can only reach a few drop points today. It should pick the `k` **closest** ones.

Given a list of `points` `[x, y]` and an integer `k`, return the `k` points closest to the origin by straight-line distance, in any order. The answer is unique.

### Examples

**Example 1**
Input: `points = [[3, 3], [5, -1], [-2, 4], [1, 1]]`, `k = 2`
Output: `[[1, 1], [3, 3]]`
Why: squared distances are 18, 26, 20 and 2.

**Example 2**
Input: `points = [[0, 2], [2, 0]]`, `k = 2`
Output: `[[0, 2], [2, 0]]`

**Example 3**
Input: `points = [[-4, 0], [6, 6], [1, -2]]`, `k = 1`
Output: `[[1, -2]]`

### Constraints

- Up to 10⁴ points with coordinates between -10⁴ and 10⁴; `1 ≤ k ≤ len(points)`.
