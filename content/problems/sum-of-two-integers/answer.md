## Intuition

In binary, `a ^ b` is the sum **ignoring carries**, and `(a & b) << 1` is exactly the carries. Add those two the same way, and repeat until there is no carry. Python integers are unbounded, so keep everything to 32 bits with a mask and convert back to a signed value at the end.

## Brute force idea

Step `a` up or down by one `|b|` times, using `-~a` (which is `a + 1`) and `~-a` (which is `a - 1`). O(|b|).

## Better idea

Ripple-carry adder: for each of the 32 bit positions, compute the sum bit and the carry from the two input bits and the incoming carry. Always 32 steps.

## Optimal idea

Loop `a, b = (a ^ b) & mask, ((a & b) << 1) & mask` until `b == 0`, then convert from 32-bit two's complement. Runs only as many rounds as the longest carry chain.

## Dry run

Optimal solution on `a = 5` (0101), `b = 9` (1001):

| round | a = a ^ b | b = carries |
|---|---|---|
| 1 | 1100 | 0010 |
| 2 | 1110 | 0000 |

Result: 1110 = 14.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(|b|) | O(1) |
| Better | O(32) | O(1) |
| Optimal | O(longest carry chain), at most 32 rounds | O(1) |

## Common pitfalls

- Infinite loop with negative numbers in Python if you don't mask to 32 bits.
- Forgetting to convert the 32-bit result back to a negative number.
- Shifting the carry right instead of left.

## Similar problems

- Add Binary
- Add Two Numbers
- Divide Two Integers
