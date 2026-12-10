## Intuition

Shifting `i` right by one drops its last bit, giving a **smaller** number whose count is already known. So `bits[i] = bits[i >> 1] + (i & 1)`.

## Brute force idea

For each number, shift through its bits and count. O(n log n).

## Better idea

For each number, clear the lowest set bit until zero. O(n × average number of 1 bits).

## Optimal idea

DP: `bits[i] = bits[i >> 1] + (i & 1)`. O(n), one step per number.

## Dry run

Optimal solution, `n = 5`:

| i | binary | i >> 1 | bits |
|---|---|---|---|
| 1 | 1 | 0 | 0 + 1 = 1 |
| 2 | 10 | 1 | 1 + 0 = 1 |
| 3 | 11 | 1 | 1 + 1 = 2 |
| 4 | 100 | 2 | 1 + 0 = 1 |
| 5 | 101 | 2 | 1 + 1 = 2 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n log n) | O(1) extra |
| Better | O(n * bits set) | O(1) extra |
| Optimal | O(n) | O(1) extra |

## Common pitfalls

- Returning `n` values instead of `n + 1`.
- Using `i - 1` instead of `i >> 1` as the smaller number.
- Forgetting that 0 has zero bits.

## Similar problems

- Number of 1 Bits
- Reverse Bits
- Binary Watch
