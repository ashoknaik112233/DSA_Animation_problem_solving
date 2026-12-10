## Intuition

"Everything except me" splits neatly into **everything to my left** times **everything to my right**. If we know the product of each prefix and each suffix, every answer is a single multiplication.

## Brute force idea

For each position `i`, loop over all positions `j != i` and multiply. That is n · (n − 1) multiplications: O(n²).

## Better idea

Build two helper arrays in two passes: `prefix[i]` = product of `nums[0..i-1]`, and `suffix[i]` = product of `nums[i+1..]`. Then `answer[i] = prefix[i] * suffix[i]`. Three linear passes: O(n) time, but O(n) extra memory for the helpers.

## Optimal idea

Reuse the output array as the prefix array. First pass: write the left products into `answer`. Second pass, right to left: keep the right product in one variable `right` and multiply it into `answer[i]`, then update `right *= nums[i]`. Still O(n), but only O(1) extra space.

## Dry run

Optimal solution on `nums = [2, 3, 5, 4]`:

| pass | i | answer after | right |
|---|---|---|---|
| left | 0..3 | [1, 2, 6, 30] | – |
| right | 3 | [1, 2, 6, **30**] | 1 → 4 |
| right | 2 | [1, 2, **24**, 30] | 4 → 20 |
| right | 1 | [1, **40**, 24, 30] | 20 → 60 |
| right | 0 | [**60**, 40, 24, 30] | 60 → 120 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n²) | O(1) extra |
| Better | O(n) | O(n) extra |
| Optimal | O(n) | O(1) extra (output not counted) |

## Common pitfalls

- Using division: it breaks as soon as the list contains a zero.
- Off-by-one in the prefix: `prefix[i]` must *exclude* `nums[i]`.
- Updating `right` before multiplying it into `answer[i]`.

## Similar problems

- Trapping Rain Water
- Maximum Product Subarray
- Range Sum Query – Immutable
