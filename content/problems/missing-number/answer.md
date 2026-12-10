## Intuition

XOR every number from `0` to `n` together with every number in the list. Each number that is present appears twice and cancels out; the missing number appears once and survives.

## Brute force idea

For each candidate `0 … n`, scan the list to see if it's there. O(n²).

## Better idea

Put the numbers in a set and look for the candidate that isn't in it. O(n) time and memory.

## Optimal idea

Start with `n` and XOR in each index `i` and each value `nums[i]`. O(n) time, O(1) memory, and no risk of overflow (unlike summing).

## Dry run

Optimal solution on `[0, 4, 1, 2]` (n = 4):

| i | nums[i] | running XOR |
|---|---|---|
| – | – | 4 |
| 0 | 0 | 4 |
| 1 | 4 | 1 |
| 2 | 1 | 2 |
| 3 | 2 | 3 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(1) |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Forgetting that `n` itself is a candidate (start the XOR with `n`).
- Summing in a fixed-width language where the sum can overflow.
- Sorting first, which is slower than needed.

## Similar problems

- Single Number
- Find All Numbers Disappeared in an Array
- First Missing Positive
