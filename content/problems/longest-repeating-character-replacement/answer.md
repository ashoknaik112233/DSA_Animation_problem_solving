## Intuition

A window can be made uniform when `window length - count of its most common letter ≤ k`: we keep the majority letter and repaint the rest. So we want the longest window that passes this test.

## Brute force idea

Try every start, extend the end one letter at a time while keeping counts, and test the rule each time. O(n²) windows (each check scans at most 26 counts).

## Better idea

Slide a window: grow it on the right, and while it fails the rule, shrink it from the left. Recompute the max count from the 26 counters at each step: O(26·n).

## Optimal idea

Same window, but keep `best_freq`, the highest count seen so far, and **never lower it**. A window only beats the answer if it has a higher frequency, so a stale `best_freq` never gives a wrong answer, and the window just slides instead of shrinking. O(n).

## Dry run

Optimal solution on `"ABBCB"`, `k = 1`:

| right | char | best_freq | window | valid? | best |
|---|---|---|---|---|---|
| 0 | A | 1 | A | yes | 1 |
| 1 | B | 1 | AB | yes | 2 |
| 2 | B | 2 | ABB | yes | 3 |
| 3 | C | 2 | ABBC | no → drop A | 3 |
| 4 | B | 3 | BBCB | yes | 4 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(26 * n^2) | O(26) |
| Better | O(26 * n) | O(26) |
| Optimal | O(n) | O(26) |

## Common pitfalls

- Shrinking with a `while` and recomputing max counts each time without need.
- Forgetting to decrement the count of the letter that leaves the window.
- Thinking `best_freq` must be exact: it may be stale without breaking the answer.

## Similar problems

- Max Consecutive Ones III
- Longest Substring Without Repeating Characters
- Minimum Window Substring
