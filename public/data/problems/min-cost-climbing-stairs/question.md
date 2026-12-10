Each step of a staircase has a toll `cost[i]` that you pay when you stand on it. From a step you may climb **one or two** steps. You can start on step `0` or step `1`, and the top is just past the last step.

Return the minimum total toll to reach the top.

### Examples

**Example 1**
Input: `cost = [4, 9, 3, 8, 2]`
Output: `9`
Why: start at step 0 (4), jump to step 2 (3), jump to step 4 (2), then to the top.

**Example 2**
Input: `cost = [5, 1]`
Output: `1`

**Example 3**
Input: `cost = [2, 2, 2, 2]`
Output: `4`

### Constraints

- `2 ≤ len(cost) ≤ 1000`; tolls between 0 and 999.
