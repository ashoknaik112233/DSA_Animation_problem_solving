## Intuition

Look at cars from the one **closest to the finish** backward. A car joins the fleet ahead if, driving freely, it would arrive no later than that fleet; otherwise it becomes a new, slower fleet leader.

## Brute force idea

For each car, compute its free arrival time and compare it with every car ahead of it: it leads a new fleet only if it arrives later than all of them. O(n²).

## Better idea

Sort cars by position from the front. Keep a stack of fleet arrival times; push a car's time only if it is larger than the top (it cannot catch up). The stack size is the answer. O(n log n).

## Optimal idea

The stack only ever needs its top, so keep a single `slowest` time. O(n log n) for the sort and O(1) extra space for the scan.

## Dry run

Optimal solution on Example 1 (sorted from the front):

| position | time | slowest before | new fleet? | fleets |
|---|---|---|---|---|
| 14 | 3 | 0 | yes | 1 |
| 10 | 5 | 3 | yes | 2 |
| 6 | 14 | 5 | yes | 3 |
| 2 | 3.6 | 14 | no | 3 |
| 0 | 5 | 14 | no | 3 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(n) |
| Better | O(n log n) | O(n) |
| Optimal | O(n log n) | O(1) besides the sort |

## Common pitfalls

- Sorting from the back instead of the front.
- Using `<` instead of `<=` when comparing times: equal times merge.
- Integer division for times: use real division.

## Similar problems

- Car Fleet II
- Daily Temperatures
- Merge Intervals
