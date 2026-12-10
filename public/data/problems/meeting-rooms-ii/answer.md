## Intuition

The answer is the largest number of meetings running **at the same moment**. Walking through time, each start needs a room and each end frees one.

## Brute force idea

For every time unit in the schedule, count the meetings running then, and take the maximum. O(n·T).

## Better idea

Sort by start and keep a min-heap of end times of rooms in use. Before each meeting, free the room whose meeting ended earliest if it has ended. The heap's largest size is the answer. O(n log n).

## Optimal idea

Sort starts and ends separately. Sweep the starts; while the earliest unprocessed end is ≤ the current start, a room frees up. O(n log n), no heap.

## Dry run

Optimal solution on Example 1 (starts 1 2 4 7, ends 5 6 8 9):

| start | ends ≤ start | rooms in use | max |
|---|---|---|---|
| 1 | – | 1 | 1 |
| 2 | – | 2 | 2 |
| 4 | – | 3 | 3 |
| 7 | 5, 6 | 2 | 3 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * T) | O(1) |
| Better | O(n log n) | O(n) |
| Optimal | O(n log n) | O(n) |

## Common pitfalls

- Treating a meeting that starts exactly at another's end as overlapping.
- Forgetting to sort starts and ends independently in the sweep.
- Returning the final number of rooms in use instead of the maximum.

## Similar problems

- Meeting Rooms
- Car Pooling
- Minimum Number of Arrows to Burst Balloons
