## Intuition

Hours needed at speed `k` is `sum(ceil(p / k))`, which only goes **down** as `k` grows. So speeds split into "too slow" then "fast enough", and we want the first fast-enough one: a perfect binary search.

## Brute force idea

Try `k = 1, 2, 3, …` and return the first speed that fits. O(max(piles) · n) in the worst case.

## Better idea

Start at `ceil(sum(piles) / h)`, since no slower speed can possibly finish, then count upward. Still linear in the worst case, but skips many hopeless speeds.

## Optimal idea

Binary-search `k` between 1 and `max(piles)`: if speed `mid` fits, the answer is `mid` or smaller (`hi = mid`); otherwise it is larger (`lo = mid + 1`). O(n · log max(piles)).

## Dry run

Optimal solution on `[3, 6, 7, 11]`, `h = 8`:

| lo | hi | mid | hours | fits? |
|---|---|---|---|---|
| 1 | 11 | 6 | 6 | yes → hi = 6 |
| 1 | 6 | 3 | 10 | no → lo = 4 |
| 4 | 6 | 5 | 8 | yes → hi = 5 |
| 4 | 5 | 4 | 8 | yes → hi = 4 → answer 4 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(max(piles) * n) | O(1) |
| Better | O((max(piles) - total / h) * n) | O(1) |
| Optimal | O(n log max(piles)) | O(1) |

## Common pitfalls

- Using `p // k` instead of a ceiling: a partial basket still costs a whole hour.
- Setting `hi = mid - 1` when `mid` works and losing the answer.
- Starting the search at 0 and dividing by zero.

## Similar problems

- Capacity To Ship Packages Within D Days
- Split Array Largest Sum
- Minimum Number of Days to Make m Bouquets
