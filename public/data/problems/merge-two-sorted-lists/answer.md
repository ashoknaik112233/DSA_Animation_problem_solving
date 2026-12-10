## Intuition

The smallest remaining value is always at the **front** of one of the two lists. Take it, attach it to the result, and repeat.

## Brute force idea

Collect all values, sort them, and build a new list. O((m + n) log(m + n)) and new nodes.

## Better idea

Recursively: the smaller head comes first and its `next` is the merge of the rest. O(m + n) time, O(m + n) call stack.

## Optimal idea

A `dummy` node and a `tail` pointer: repeatedly attach the smaller head and advance; at the end attach whatever is left. O(m + n) time, O(1) space.

## Dry run

Optimal solution on `a = [2, 5, 9]`, `b = [1, 5, 6, 12]`:

| a head | b head | take | result |
|---|---|---|---|
| 2 | 1 | 1 | 1 |
| 2 | 5 | 2 | 1 2 |
| 5 | 5 | 5 (a) | 1 2 5 |
| 9 | 5 | 5 | 1 2 5 5 |
| 9 | 6 | 6 | … 6 |
| 9 | 12 | 9 | … 9, then attach 12 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O((m + n) log(m + n)) | O(m + n) |
| Better | O(m + n) | O(m + n) call stack |
| Optimal | O(m + n) | O(1) |

## Common pitfalls

- Forgetting to attach the remaining nodes when one list runs out.
- Returning `dummy` instead of `dummy.next`.
- Creating new nodes when the task asks to splice existing ones.

## Similar problems

- Merge k Sorted Lists
- Merge Sorted Array
- Sort List
