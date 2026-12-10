With unlimited coins of each value in `coins`, in how many **different combinations** can you make exactly `amount`? Order doesn't matter: 1 + 2 and 2 + 1 are the same combination.

### Examples

**Example 1**
Input: `amount = 6`, `coins = [1, 3, 4]`
Output: `4`
Why: 1+1+1+1+1+1, 1+1+1+3, 3+3, 1+1+4.

**Example 2**
Input: `amount = 3`, `coins = [2]`
Output: `0`

**Example 3**
Input: `amount = 0`, `coins = [7]`
Output: `1`
Why: the empty combination.

### Constraints

- Up to 300 distinct coins; `0 ≤ amount ≤ 5000`.
