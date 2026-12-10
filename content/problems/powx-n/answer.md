## Intuition

`x¹⁰ = (x⁵)²` and `x⁵ = x · (x²)²`. Every time the exponent is halved, one squaring does the work of many multiplications. A negative exponent is the same as a positive one applied to `1 / x`.

## Brute force idea

Multiply `x` by itself `|n|` times. O(n), which is far too slow for `n` near 2³¹.

## Better idea

Recursion: `pow(x, n) = pow(x, n // 2)²`, times `x` if `n` is odd. O(log n) time and O(log n) recursion depth.

## Optimal idea

Iterative binary exponentiation: while `n > 0`, multiply the result by `x` when the lowest bit is 1, square `x`, and shift `n` right. O(log n) time, O(1) memory.

## Dry run

Optimal solution on `x = 3`, `n = 5` (binary 101):

| bit | result | x after squaring |
|---|---|---|
| 1 | 3 | 9 |
| 0 | 3 | 81 |
| 1 | 243 | 6561 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) | O(1) |
| Better | O(log n) | O(log n) recursion |
| Optimal | O(log n) | O(1) |

## Common pitfalls

- Forgetting negative exponents.
- Computing the half power twice in the recursion, which brings back O(n).
- Negating `n = -2³¹` in a fixed-width integer language.

## Similar problems

- Super Pow
- Sqrt(x)
- Count Good Numbers
