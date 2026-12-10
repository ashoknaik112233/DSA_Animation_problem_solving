A cashier has unlimited coins of each value in `coins` and must give exactly `amount` in change, using as **few coins** as possible.

Return the smallest number of coins, or `-1` if the amount can't be made.

### Examples

**Example 1**
Input: `coins = [1, 4, 5]`, `amount = 8`
Output: `2`
Why: 4 + 4. (Taking the 5 first needs 5 + 1 + 1 + 1.)

**Example 2**
Input: `coins = [3]`, `amount = 7`
Output: `-1`

**Example 3**
Input: `coins = [2]`, `amount = 0`
Output: `0`

### Constraints

- Up to 12 coin values; `0 ≤ amount ≤ 10 000`.
