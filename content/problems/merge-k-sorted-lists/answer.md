## Intuition

The next smallest value is always one of the `k` **current heads**. The question is how quickly we can find the smallest head over and over.

## Brute force idea

At every step scan all `k` heads for the smallest, attach it and advance that list. O(N·k) for N nodes.

## Better idea

Keep the current heads in a min-heap. Pop the smallest, attach it, push its successor. O(N log k) time, O(k) heap.

## Optimal idea

Divide and conquer: merge list pairs (0,1), (2,3), …, then pairs of the results, until one list remains. Each round touches all N nodes and there are log k rounds: O(N log k) time with O(1) extra space.

## Dry run

Optimal solution on `[[1, 4, 7], [2, 3, 9], [5, 6]]`:

| round | lists |
|---|---|
| start | [1,4,7] [2,3,9] [5,6] |
| 1 | [1,2,3,4,7,9] [5,6] |
| 2 | [1,2,3,4,5,6,7,9] |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(N * k) | O(1) |
| Better | O(N log k) | O(k) |
| Optimal | O(N log k) | O(1) extra |

## Common pitfalls

- Pushing nodes into a heap without a tie-breaker (nodes cannot be compared).
- Merging lists one after another into a growing result: O(N·k).
- Not handling empty lists or an empty input.

## Similar problems

- Merge Two Sorted Lists
- Ugly Number II
- Find K Pairs with Smallest Sums
