A stonemason repeatedly takes the **two heaviest** stones and smashes them together. Equal stones both shatter; otherwise the lighter one shatters and the heavier one keeps the difference as its new weight.

Given the `stones`, return the weight of the last stone left, or `0` if none remain.

### Examples

**Example 1**
Input: `stones = [3, 7, 2, 8, 1]`
Output: `1`
Why: 8 vs 7 → 1; 3 vs 2 → 1; 1 vs 1 → 0; one stone of weight 1 remains.

**Example 2**
Input: `stones = [4, 4]`
Output: `0`

**Example 3**
Input: `stones = [9]`
Output: `9`

### Constraints

- Up to 30 stones weighing between 1 and 1000.
