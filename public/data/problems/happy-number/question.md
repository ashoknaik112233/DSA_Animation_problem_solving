Start with a number, replace it by the **sum of the squares of its digits**, and repeat. The number is *happy* if this eventually reaches `1`; otherwise it loops forever.

Given `n`, return `True` if it is happy.

### Examples

**Example 1**
Input: `n = 7`
Output: `True`
Why: 7 → 49 → 97 → 130 → 10 → 1.

**Example 2**
Input: `n = 2`
Output: `False`
Why: 2 → 4 → 16 → 37 → 58 → 89 → 145 → 42 → 20 → 4 → … loops.

**Example 3**
Input: `n = 1`
Output: `True`

### Constraints

- `1 ≤ n ≤ 2³¹ - 1`.
