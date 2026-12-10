## Intuition

Add one at the **end**. A 9 becomes 0 and passes the carry to the left; any other digit simply goes up by one and the carry stops there. If every digit was 9, a new leading 1 appears.

## Brute force idea

Turn the digits into an integer, add one, and turn it back into a list. Simple, but it builds a number as long as the input.

## Better idea

Walk from the end with a carry, building a new list of digits, and reverse it at the end. O(n).

## Optimal idea

Walk from the end in place: set 9s to 0, and at the first non-9 add one and return immediately. Only if all digits were 9, put a 1 in front. O(n) worst case, O(1) typical.

## Dry run

Optimal solution on `[4, 9, 9]`:

| index | digit | action |
|---|---|---|
| 2 | 9 | → 0, carry on |
| 1 | 9 | → 0, carry on |
| 0 | 4 | → 5, return [5, 0, 0] |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) | O(n) |
| Better | O(n) | O(n) |
| Optimal | O(n) worst case | O(1) extra |

## Common pitfalls

- Forgetting the all-9s case (the list grows by one).
- Adding one to the first digit instead of the last.
- Continuing the loop after the carry has stopped.

## Similar problems

- Add Binary
- Add Two Numbers
- Multiply Strings
