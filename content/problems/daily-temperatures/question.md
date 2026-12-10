A gardener writes down the temperature each day and wants to know, for every day, how long they must wait for a **warmer** one.

Given `temps`, return a list `wait` where `wait[i]` is the number of days after day `i` until a strictly warmer temperature. If no warmer day comes, use `0`.

### Examples

**Example 1**
Input: `temps = [70, 68, 72, 69, 71, 75, 66]`
Output: `[2, 1, 3, 1, 1, 0, 0]`

**Example 2**
Input: `temps = [40, 50, 60]`
Output: `[1, 1, 0]`

**Example 3**
Input: `temps = [55, 55, 54]`
Output: `[0, 0, 0]`
Why: equal is not warmer.

### Constraints

- Up to 10⁵ days; temperatures are between 30 and 100.
