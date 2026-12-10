## Intuition

The k-th largest value sits at index `n - k` of the sorted list. We don't need the rest of the sorted order, only the value that would land at that index.

## Brute force idea

Sort and read index `n - k`. O(n log n).

## Better idea

A min-heap of size `k`: after scanning everything, it holds the `k` largest values and its top is the answer. O(n log k).

## Optimal idea

Quickselect: partition around a pivot (smaller left, larger right). If the pivot lands at `n - k` we are done; otherwise continue on the side that contains `n - k` only. O(n) average.

## Dry run

Optimal solution on `[5, 3, 8, 6]`, `k = 4` (target index 0):

| range | pivot | after partition | pivot index | next |
|---|---|---|---|---|
| 0–3 | 6 | 5 3 6 8 | 2 | go left |
| 0–1 | 3 | 3 5 | 0 | found 3 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n log n) | O(n) |
| Better | O(n log k) | O(k) |
| Optimal | O(n) on average | O(1) extra |

## Common pitfalls

- Confusing the k-th largest with the k-th smallest index.
- Removing duplicates: the k-th largest counts repeated values.
- Always picking the first element as pivot on sorted input (random pivots avoid O(n²)).

## Similar problems

- Kth Largest Element in a Stream
- K Closest Points to Origin
- Top K Frequent Elements
