## Intuition

Only the **k largest** scores matter: the answer is the smallest of them. A min-heap of size `k` keeps exactly those, with the answer on top.

## Brute force idea

Append each new score and sort the whole list, then read index `-k`. O(n log n) per arrival.

## Better idea

Keep the list sorted with a binary-search insertion. O(n) per arrival (shifting elements).

## Optimal idea

A min-heap of at most `k` scores: push the new score, pop if the heap grew past `k`, and read the top. O(log k) per arrival.

## Dry run

Optimal solution on Example 1 (`k = 3`, heap starts as {4, 5, 8}):

| add | heap after | answer |
|---|---|---|
| 3 | 4 5 8 | 4 |
| 5 | 5 5 8 | 5 |
| 10 | 5 8 10 | 5 |
| 9 | 8 9 10 | 8 |
| 4 | 8 9 10 | 8 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n log n) per add | O(n) |
| Better | O(n) per add | O(n) |
| Optimal | O(log k) per add | O(k) |

## Common pitfalls

- Using a max-heap of everything, which makes each answer O(k log n).
- Forgetting to shrink the initial list down to `k` elements.
- Reading the heap top before it holds `k` values.

## Similar problems

- Kth Largest Element in an Array
- Find Median from Data Stream
- Top K Frequent Elements
