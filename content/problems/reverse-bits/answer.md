## Intuition

Reversing a sequence can be done by swapping its two halves, then swapping the halves inside each half, and so on. For 32 bits that's 5 rounds: 16, 8, 4, 2 and 1-bit blocks.

## Brute force idea

Write the 32-bit binary string, reverse it and convert back. Simple, but works on characters rather than bits.

## Better idea

Loop 32 times: shift the result left and append the lowest bit of `n`, then shift `n` right. O(32).

## Optimal idea

Five mask-and-shift swaps of 16, 8, 4, 2 and 1-bit blocks. O(log 32) = 5 steps.

## Dry run

Better solution on `n = 6` (…0110):

| step | bit taken | result (low bits) |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 1 | 01 |
| 3 | 1 | 011 |
| 4–32 | 0 | 011 followed by 29 zeros = 1610612736 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(32) | O(32) |
| Better | O(32) | O(1) |
| Optimal | O(log 32) | O(1) |

## Common pitfalls

- Reversing only the significant bits instead of all 32.
- Forgetting to mask to 32 bits in Python, where integers are unbounded.
- Mixing up the shift directions in the swap masks.

## Similar problems

- Number of 1 Bits
- Reverse Integer
- Counting Bits
