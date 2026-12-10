## Intuition

This is the column addition from school: add the digits in the current column plus the carry, write down `sum % 10`, carry `sum // 10`. The lists already start with the ones column.

## Brute force idea

Turn both lists into integers, add them, and turn the result back into a list of digits. Fine in Python, but in most languages a 100-digit number overflows.

## Better idea

Recursive column addition: add the two current digits and the carry, then recurse on the next nodes. O(max(m, n)) time and call stack.

## Optimal idea

Iterative column addition with a dummy head, continuing while either list or the carry remains. O(max(m, n)) time, O(1) extra space besides the result.

## Dry run

Optimal solution on `a = [9, 9]`, `b = [1]`:

| column | digits | carry in | sum | write | carry out |
|---|---|---|---|---|---|
| 1 | 9 + 1 | 0 | 10 | 0 | 1 |
| 2 | 9 + 0 | 1 | 10 | 0 | 1 |
| 3 | – | 1 | 1 | 1 | 0 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(m + n) | O(m + n), needs big-number support |
| Better | O(max(m, n)) | O(max(m, n)) call stack |
| Optimal | O(max(m, n)) | O(1) besides the result |

## Common pitfalls

- Forgetting the final carry (99 + 1).
- Stopping when the shorter list ends.
- Reading the digits in the wrong order.

## Similar problems

- Add Two Numbers II
- Multiply Strings
- Plus One
