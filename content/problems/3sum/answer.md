## Intuition

Fix one value `a`; now we need two more values that sum to `-a`. That is the Two Sum problem, repeated once for every choice of `a`. The other half of the difficulty is **duplicates**: the same values can appear at several positions, but each value-triple must be reported once.

## Brute force idea

Try all index triples `i < j < k`. When the sum is zero, store the triple in sorted form inside a set so repeats collapse. O(n³) time.

## Better idea

Fix `i`, then solve Two Sum on the rest with a hash set: walk `j` forward, and if `-(nums[i] + nums[j])` was already seen after `i`, we have a triple. Still deduplicate with a set of sorted tuples. That is O(n²) time with O(n) extra memory for the sets.

## Optimal idea

Sort the list first. For each `i` (skipping a value equal to the previous one), run two pointers `left = i + 1` and `right = n - 1`:

- sum too small → `left += 1`; too large → `right -= 1`;
- sum zero → record it, then move both pointers past equal values.

Sorting makes duplicates adjacent, so they are skipped without any set, and the two-pointer walk is linear per `i`: O(n²) total, O(1) extra space besides the output.

## Dry run

Optimal solution on `nums = [-2, 0, 3, -1, 1, 2]` → sorted `[-2, -1, 0, 1, 2, 3]`:

| i (value) | left, right | sum | action |
|---|---|---|---|
| 0 (-2) | 1, 5 | -2 - 1 + 3 = 0 | record [-2, -1, 3]; move both |
| 0 (-2) | 2, 4 | -2 + 0 + 2 = 0 | record [-2, 0, 2]; move both |
| 0 (-2) | 3, 3 | – | pointers met |
| 1 (-1) | 2, 5 | 2 | too big → right = 4 |
| 1 (-1) | 2, 4 | 1 | too big → right = 3 |
| 1 (-1) | 2, 3 | 0 | record [-1, 0, 1]; move both |
| 2 (0) | 3, 5 | 5 | too big … no more zeros |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n³) | O(t) for the set of triples |
| Better | O(n²) | O(n + t) |
| Optimal | O(n²) | O(1) extra (plus sorting) |

## Common pitfalls

- Skipping duplicates of `nums[i]` by comparing with `nums[i + 1]` instead of `nums[i - 1]` – that drops valid triples like `[-1, -1, 2]`.
- Forgetting to move *past* equal values after recording a triple.
- Stopping early is allowed once `nums[i] > 0` in the sorted list – three positives cannot sum to zero.

## Similar problems

- Two Sum
- Two Sum II – Input Array Is Sorted
- 3Sum Closest
- 4Sum
