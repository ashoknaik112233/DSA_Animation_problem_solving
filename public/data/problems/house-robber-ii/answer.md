## Intuition

The first and last house can't both be taken. So either the first house is left out or the last one is, and each case is the ordinary straight-street House Robber.

## Brute force idea

Recursion that also remembers whether house 0 was taken, and forbids the last house in that case. O(2ⁿ).

## Better idea

The same recursion memoised on `(i, first_taken)`. O(n) time and memory.

## Optimal idea

Run the two-variable House Robber pass on `nums[1:]` and on `nums[:-1]`, and take the larger. With one house, the answer is that house. O(n) time, O(1) memory.

## Dry run

Optimal solution on `[4, 2, 6, 5]`:

| street | houses | best |
|---|---|---|
| without first | 2, 6, 5 | 7 |
| without last | 4, 2, 6 | 10 |

Answer: 10.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2^n) | O(n) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Forgetting the single-house case (both slices are empty).
- Excluding both the first and last house at once, which can miss the best answer.
- Reusing House Robber without handling the circle.

## Similar problems

- House Robber
- House Robber III
- Pizza With 3n Slices
