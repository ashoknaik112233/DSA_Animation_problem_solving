A trader looks back at a week of closing prices and wonders what the single best trade would have earned.

You get a list `prices` where `prices[i]` is the price on day `i`. You may buy once and sell once, and the sale must happen on a **later** day than the purchase. Return the largest profit you could make. If no trade makes money, return `0`.

### Examples

**Example 1**
Input: `prices = [9, 4, 6, 2, 8, 5, 7]`
Output: `6`
Why: buy on day 3 at `2`, sell on day 4 at `8`.

**Example 2**
Input: `prices = [5, 4, 4, 1]`
Output: `0`
Why: the price never rises after any day, so the best choice is not to trade.

**Example 3**
Input: `prices = [2, 9, 1, 5]`
Output: `7`
Why: buying at 1 later is cheaper, but selling at 9 after buying at 2 earns more.

### Constraints

- There are between 1 and 10⁵ days.
- Each price is between 0 and 10⁴.
