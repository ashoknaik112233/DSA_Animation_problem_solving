Stepping stones in a river are listed in `nums`: from stone `i` you can jump **up to** `nums[i]` stones forward. You start on the first stone.

Return `True` if you can reach the last stone.

### Examples

**Example 1**
Input: `nums = [1, 3, 0, 0, 2]`
Output: `True`
Why: 0 → 1 → 4.

**Example 2**
Input: `nums = [3, 1, 0, 0, 5]`
Output: `False`
Why: every route ends on stone 3, which has jump length 0.

**Example 3**
Input: `nums = [0]`
Output: `True`

### Constraints

- Up to 10⁴ stones; jump lengths between 0 and 10⁵.
