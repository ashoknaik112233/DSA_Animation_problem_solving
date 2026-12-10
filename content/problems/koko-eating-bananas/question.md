A hungry panda has `h` hours to finish several baskets of bamboo shoots. Each hour it picks **one** basket and eats up to `k` shoots from it; if the basket has fewer, it finishes that basket and rests for the rest of the hour.

Given `piles` (shoots per basket) and `h`, return the **smallest** whole speed `k` that lets the panda finish everything within `h` hours.

### Examples

**Example 1**
Input: `piles = [3, 6, 7, 11]`, `h = 8`
Output: `4`
Why: at speed 4 it needs 1 + 2 + 2 + 3 = 8 hours; at speed 3 it would need 10.

**Example 2**
Input: `piles = [9, 4]`, `h = 2`
Output: `9`
Why: with one hour per basket, the speed must cover the biggest basket.

**Example 3**
Input: `piles = [5, 5, 5]`, `h = 6`
Output: `3`

### Constraints

- Up to 10⁴ baskets with at most 10⁹ shoots each; `len(piles) ≤ h ≤ 10⁹`.
