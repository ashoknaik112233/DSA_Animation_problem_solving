## Intuition

Take digits off the end with `x % 10` and push them onto the result with `result * 10 + digit`. The only catch is the 32-bit limit, which has to be checked **before** the result gets too big.

## Brute force idea

Reverse the string of digits, put the sign back and check the range at the end. Simple, but it relies on unbounded integers.

## Better idea

Pop digits arithmetically into the result, then check the range at the end. Works in Python but would overflow in fixed-width languages.

## Optimal idea

Pop digits, and before each `result * 10 + digit` check that it stays within `2³¹ - 1` (comparing with `limit // 10`). O(number of digits), no overflow at any point.

## Dry run

Optimal solution on `x = -345`:

| remaining | digit | result |
|---|---|---|
| 345 | 5 | 5 |
| 34 | 4 | 54 |
| 3 | 3 | 543 |

Sign restored: -543.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(d) | O(d) |
| Better | O(d) | O(1) |
| Optimal | O(d) | O(1) |

## Common pitfalls

- Using Python's `%` on negative numbers (it rounds towards minus infinity); work with the absolute value.
- Checking the range only after the result has already overflowed (in fixed-width languages).
- Keeping trailing zeros as leading zeros.

## Similar problems

- Palindrome Number
- String to Integer (atoi)
- Reverse Bits
