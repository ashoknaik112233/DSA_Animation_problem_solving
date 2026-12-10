A row of stone pillars of different heights stands in the rain. Water collects in the dips between taller pillars.

Given `height`, the heights of pillars of width 1 placed side by side, return how many units of water stay trapped after the rain.

### Examples

**Example 1**
Input: `height = [3, 0, 2, 0, 4, 1, 2]`
Output: `8`
Why: the columns hold `0, 3, 1, 3, 0, 1, 0` units.

**Example 2**
Input: `height = [2, 1, 3]`
Output: `1`

**Example 3**
Input: `height = [5, 4, 1]`
Output: `0`
Why: the heights only go down, so water runs off the right side.

### Constraints

- Up to 2·10⁴ pillars, each between 0 and 10⁵ tall.
