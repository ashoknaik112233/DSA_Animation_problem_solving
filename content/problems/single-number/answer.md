## Intuition

XOR has two handy rules: `a ^ a = 0` and `a ^ 0 = a`, and the order doesn't matter. XOR-ing the whole list cancels every pair and leaves the single number.

## Brute force idea

For each number, count how often it appears with a full scan. O(n²).

## Better idea

Add each number to a set, or remove it if it's already there. The one left at the end is the answer. O(n) time, O(n) memory.

## Optimal idea

XOR all the numbers together. O(n) time, O(1) memory.

## Dry run

Optimal solution on `[7, 3, 5, 3, 7]`:

| x | running XOR |
|---|---|
| 7 | 7 |
| 3 | 4 |
| 5 | 1 |
| 3 | 2 |
| 7 | 5 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(1) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Sorting first, which costs O(n log n) for no reason.
- Starting the XOR at 1 instead of 0.
- Assuming XOR fails on negative numbers (it works on any integers).

## Similar problems

- Single Number II
- Missing Number
- Find the Difference
