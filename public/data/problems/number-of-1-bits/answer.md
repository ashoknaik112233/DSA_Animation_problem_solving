## Intuition

Subtracting 1 from a number flips its **lowest 1 bit** to 0 and the zeros below it to 1. So `n & (n - 1)` is `n` with its lowest set bit removed. Count how many times you can do that before reaching 0.

## Brute force idea

Check all 32 bit positions with a shift and a mask. Always 32 steps.

## Better idea

Shift right until the number is 0, adding the lowest bit each time. As many steps as the position of the highest 1 bit.

## Optimal idea

Repeat `n &= n - 1` and count. As many steps as there are 1 bits.

## Dry run

Optimal solution on `n = 11`:

| n (binary) | n & (n - 1) | count |
|---|---|---|
| 1011 | 1010 | 1 |
| 1010 | 1000 | 2 |
| 1000 | 0000 | 3 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(32) | O(1) |
| Better | O(position of the highest 1 bit) | O(1) |
| Optimal | O(number of 1 bits) | O(1) |

## Common pitfalls

- Using `>>` on a negative number in languages where it sign-extends forever.
- Confusing `n & (n - 1)` with `n & -n` (which isolates the lowest bit).
- Counting from bit 1 instead of bit 0.

## Similar problems

- Counting Bits
- Reverse Bits
- Power of Two
