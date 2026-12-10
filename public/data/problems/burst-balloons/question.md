A row of balloons carries numbers `nums`. Bursting balloon `i` scores `left × nums[i] × right`, where `left` and `right` are its current neighbours (a missing neighbour counts as `1`). The neighbours then become adjacent.

Return the highest total score from bursting all the balloons.

### Examples

**Example 1**
Input: `nums = [2, 4, 3]`
Output: `33`
Why: burst 4 (2×4×3 = 24), then 2 (1×2×3 = 6), then 3 (1×3×1 = 3).

**Example 2**
Input: `nums = [1, 5]`
Output: `10`

**Example 3**
Input: `nums = [5]`
Output: `5`

### Constraints

- Up to 300 balloons with values 0 to 100.
