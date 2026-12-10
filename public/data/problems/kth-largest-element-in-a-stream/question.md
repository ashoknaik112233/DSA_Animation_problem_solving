A game shows the score needed to be in the **top k** of the leaderboard. Each time a new score arrives, the board must update the k-th highest score.

Given `k`, the starting `nums`, and a list `adds` of scores arriving one by one, return the k-th largest score after each arrival.

### Examples

**Example 1**
Input: `k = 3`, `nums = [4, 5, 8, 2]`, `adds = [3, 5, 10, 9, 4]`
Output: `[4, 5, 5, 8, 8]`

**Example 2**
Input: `k = 1`, `nums = []`, `adds = [-3, -2, -4]`
Output: `[-3, -2, -2]`

**Example 3**
Input: `k = 2`, `nums = [0]`, `adds = [-1, 1]`
Output: `[-1, 0]`

### Constraints

- `1 ≤ k ≤ 10⁴`; there are always at least `k` scores when an answer is asked for.
