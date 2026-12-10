## Intuition

The most frequent task forces the shape: it needs `n` slots after each run except the last. Other tasks fill those gaps; idle time only appears when there are not enough of them.

## Brute force idea

Simulate time unit by unit. Each tick, scan all task types for the one with the most remaining runs that is not cooling down; otherwise idle. O(T · 26) where T is the total time.

## Better idea

Simulate with a max-heap of remaining counts and a queue of tasks cooling down (with the time they become free). O(T log 26).

## Optimal idea

Let `top` be the highest frequency and `ties` the number of labels with it. The schedule needs at least `(top - 1) · (n + 1) + ties` units, and never fewer than the number of tasks. O(N).

## Dry run

Optimal solution on Example 1:

| quantity | value |
|---|---|
| top (A) | 3 |
| ties | 1 |
| frame | (3 - 1) · (2 + 1) + 1 = 7 |
| answer | max(7, 6 tasks) = 7 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(T * 26), T = total time | O(26) |
| Better | O(T log 26) | O(26) |
| Optimal | O(N) | O(26) |

## Common pitfalls

- Forgetting labels that tie for the highest frequency.
- Returning the frame size when there are more tasks than slots (no idling needed).
- Treating `n` as the gap including the task itself.

## Similar problems

- Rearrange String k Distance Apart
- Reorganize String
- Task Scheduler II
