A city skyline is drawn as side-by-side bars of width 1. A billboard must be a single rectangle that fits **under** the skyline.

Given the bar heights `heights`, return the area of the largest rectangle that fits under the bars.

### Examples

**Example 1**
Input: `heights = [3, 1, 4, 5, 2, 2]`
Output: `8`
Why: height 4 over the bars at indices 2–3, or height 2 over indices 2–5.

**Example 2**
Input: `heights = [2, 2]`
Output: `4`

**Example 3**
Input: `heights = [6]`
Output: `6`

### Constraints

- Up to 10⁵ bars, each between 0 and 10⁴ tall.
