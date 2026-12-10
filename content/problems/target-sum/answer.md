## Intuition

Let `P` be the sum of the plus-signed numbers. Then `P - (total - P) = target`, so `P = (total + target) / 2`. The question becomes: how many subsets add up to `P`?

## Brute force idea

Recursion that tries `+` and `-` for every number: O(2ⁿ).

## Better idea

Memoise on `(index, running total)`: O(n × sum) states.

## Optimal idea

If `total + target` is odd or negative, the answer is 0. Otherwise count subsets with sum `P` using a 1-D table, iterating sums **downwards** so each number is used at most once. O(n × P).

## Dry run

Optimal solution on `[2, 1, 1, 2]`, target 0 → P = 3:

| after | ways[0..3] |
|---|---|
| start | 1 0 0 0 |
| 2 | 1 0 1 0 |
| 1 | 1 1 1 1 |
| 1 | 1 2 2 2 |
| 2 | 1 2 3 4 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(2^n) | O(n) |
| Better | O(n * sum) | O(n * sum) |
| Optimal | O(n * P) | O(P) |

## Common pitfalls

- Forgetting the parity check on `total + target`.
- Iterating sums upwards, which lets one number be used twice.
- Mishandling zeros (each zero doubles the count; the table handles that).

## Similar problems

- Partition Equal Subset Sum
- Last Stone Weight II
- Coin Change II
