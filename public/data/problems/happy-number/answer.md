## Intuition

The sequence of numbers either reaches 1 or falls into a **cycle**. So this is cycle detection: stop as soon as you see 1 or a number you have seen before.

## Brute force idea

Keep the numbers seen in a list and check membership by scanning it: O(k²) for a sequence of length k.

## Better idea

Keep them in a set for O(1) membership checks: O(k) time and memory.

## Optimal idea

Floyd's tortoise and hare: one pointer moves one step, the other two steps. They meet inside the cycle; the number is happy exactly when they meet at 1. O(k) time, O(1) memory.

## Dry run

Better solution on `n = 7`:

| number | seen before? |
|---|---|
| 7 | no |
| 49 | no |
| 97 | no |
| 130 | no |
| 10 | no |
| 1 | happy |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(k^2) | O(k) |
| Better | O(k) | O(k) |
| Optimal | O(k) | O(1) |

## Common pitfalls

- Looping forever without detecting the cycle.
- Squaring the whole number instead of each digit.
- Moving both Floyd pointers at the same speed.

## Similar problems

- Linked List Cycle
- Find the Duplicate Number
- Add Digits
