## Intuition

In long multiplication, digit `i` of `num1` times digit `j` of `num2` contributes to position `i + j + 1` of the result (counting from the left, with room for `m + n` digits). Add all those products into an array, then push carries left.

## Brute force idea

Turn each string into a number digit by digit, multiply, and convert back. Not allowed in the spirit of the problem, but a useful baseline.

## Better idea

School method: multiply `num1` by each digit of `num2` to get a partial-product string, shift it, and add it to a running total with string addition. O(m·n) but with many intermediate strings.

## Optimal idea

One array of `m + n` digits: add `d1 × d2` into position `i + j + 1`, carry into `i + j`, then strip leading zeros. O(m·n) time, O(m + n) memory.

## Dry run

Optimal solution on `"25"` × `"4"` (array of 3 digits):

| i, j | product | array after |
|---|---|---|
| 1, 0 (5 × 4) | 20 | 0 2 0 |
| 0, 0 (2 × 4) | 8 + 2 = 10 | 1 0 0 |

Result: `"100"`.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(m * n) big-number arithmetic | O(m + n) |
| Better | O(m * n) | O(m + n) |
| Optimal | O(m * n) | O(m + n) |

## Common pitfalls

- Returning `"000"` instead of `"0"` when one input is zero.
- Placing products at `i + j` without the extra slot.
- Forgetting to carry the tens of each product.

## Similar problems

- Add Strings
- Add Binary
- Plus One
