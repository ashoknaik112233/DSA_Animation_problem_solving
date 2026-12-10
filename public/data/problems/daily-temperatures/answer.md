## Intuition

A day keeps waiting until the first warmer day shows up. Days that are still waiting form a **decreasing** sequence: a warmer day answers all the cooler days at the top of that sequence at once.

## Brute force idea

For every day, scan forward until a warmer day appears. O(n²) in the worst case.

## Better idea

Walk the days left to right with a stack of indices still waiting. While today is warmer than the day on top of the stack, pop it and record `today - that_day`. Push today. Each day is pushed and popped once: O(n) time, O(n) stack.

## Optimal idea

Walk from the **right**. To find the next warmer day after `i`, start at `j = i + 1` and, while `temps[j] <= temps[i]`, jump straight to `j + wait[j]` (the next day warmer than `j`). Jumps skip days that cannot be the answer, giving O(n) amortised time with no extra structure besides the output.

## Dry run

Better solution on `[70, 68, 72, 69, 71, 75, 66]` (stack shows indices):

| i | temp | popped (answer) | stack after |
|---|---|---|---|
| 0 | 70 | – | 0 |
| 1 | 68 | – | 0 1 |
| 2 | 72 | 1 (1), 0 (2) | 2 |
| 3 | 69 | – | 2 3 |
| 4 | 71 | 3 (1) | 2 4 |
| 5 | 75 | 4 (1), 2 (3) | 5 |
| 6 | 66 | – | 5 6 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(1) besides the output |
| Better | O(n) | O(n) |
| Optimal | O(n) amortised | O(1) besides the output |

## Common pitfalls

- Treating an equal temperature as warmer.
- Storing temperatures instead of indices, so the distance is lost.
- In the jump version, jumping when `wait[j] == 0` (no warmer day): stop instead.

## Similar problems

- Next Greater Element I
- Online Stock Span
- Largest Rectangle in Histogram
