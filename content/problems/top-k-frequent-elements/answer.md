## Intuition

Two separate jobs: **count** how often each value appears, then **select** the `k` largest counts. Counting is easy with a dictionary; the interesting part is how cheaply we can select.

## Brute force idea

Count by hand: for every distinct value, scan the whole list to count it. Then pick the most frequent remaining value `k` times. With `u` distinct values that is O(n · u + k · u) – O(n²) in the worst case.

## Better idea

Count with a dictionary in one pass (O(n)), then sort the distinct values by count, highest first, and take the first `k`. Sorting costs O(u log u). A min-heap of size `k` is a similar middle option at O(u log k).

## Optimal idea

Counts are bounded: no value can appear more than `n` times. So use **bucket sort** – `buckets[c]` holds the values that appear exactly `c` times. Walk the buckets from `n` down to 1 and collect values until we have `k`. Everything is linear: O(n).

## Dry run

Optimal solution on `nums = [4, 4, 7, 7, 7, 2, 9, 4, 7]`, `k = 2`:

| step | state |
|---|---|
| count | {4: 3, 7: 4, 2: 1, 9: 1} |
| buckets | 1 → [2, 9], 3 → [4], 4 → [7] |
| c = 9…5 | empty |
| c = 4 | take 7 → [7] |
| c = 3 | take 4 → [7, 4], we have k values → return |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n · u) ≈ O(n²) | O(u) |
| Better | O(n + u log u) | O(u) |
| Optimal | O(n) | O(n) |

## Common pitfalls

- Making the bucket list too short: a value can appear `n` times, so you need `n + 1` buckets.
- Returning more than `k` values when the last bucket holds several entries – stop as soon as you have `k`.
- Sorting the whole input list instead of the (much smaller) table of counts.

## Similar problems

- Top K Frequent Words
- Sort Characters By Frequency
- Kth Largest Element in an Array
- K Closest Points to Origin
