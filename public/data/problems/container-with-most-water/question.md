Picture a row of upright planks of different heights; you may pick any two of them and pour water into the gap between them.

You get a list `height` where `height[i]` is the height of the plank standing at position `i`. Choosing planks `i < j` holds `(j - i) * min(height[i], height[j])` units of water – the width times the shorter plank. Return the **largest** amount of water any pair can hold. The planks cannot be tilted.

### Examples

**Example 1**
Input: `height = [3, 7, 2, 6, 4, 8, 1, 5]`
Output: `30`
Why: planks 1 and 7 are 6 apart and the shorter one is 5 tall: `6 · 5 = 30`.

**Example 2**
Input: `height = [5, 2, 6]`
Output: `10`
Why: the outer planks are 2 apart with a shorter height of 5.

**Example 3**
Input: `height = [4, 4]`
Output: `4`

### Constraints

- There are between 2 and 10⁵ planks.
- Each height is between 0 and 10⁴.
