## Intuition

The median sits between the **smaller half** and the **larger half** of the numbers. Keep the smaller half in a max-heap and the larger half in a min-heap, of equal size (or the small side one bigger); the median is read from their tops.

## Brute force idea

Keep a list and sort it for every `median` call. O(n log n) per query.

## Better idea

Keep the list sorted using binary-search insertion. `median` is O(1), `add` is O(n).

## Optimal idea

Two heaps: push into the max-heap `low`, move its largest to the min-heap `high`, and move one back if `high` became bigger. `add` is O(log n), `median` O(1).

## Dry run

Optimal solution on Example 1:

| op | low (max-heap) | high (min-heap) | median |
|---|---|---|---|
| add 5 | 5 | – | |
| add 15 | 5 | 15 | |
| median | | | (5 + 15) / 2 = 10.0 |
| add 1 | 1 5 | 15 | |
| median | | | top of low = 5.0 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n log n) per median | O(n) |
| Better | O(n) per add, O(1) per median | O(n) |
| Optimal | O(log n) per add, O(1) per median | O(n) |

## Common pitfalls

- Letting the heaps' sizes differ by more than one.
- Forgetting to negate values for the max-heap.
- Integer division for the even case.

## Similar problems

- Sliding Window Median
- Kth Largest Element in a Stream
- IPO
