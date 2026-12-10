## Intuition

The courses and prerequisites form a directed graph. Every course can be finished exactly when the graph has **no cycle**. Repeatedly taking a course with no unfinished prerequisites either clears the graph or gets stuck on a cycle.

## Brute force idea

Repeat: scan all courses, take any whose prerequisites are all done. If a full pass takes nothing, stop. Each pass scans the whole prerequisite list: O(V·E).

## Better idea

DFS from each course along its prerequisites, keeping the courses on the current path in a set. Reaching a course already on the path means a cycle. Without remembering which courses were already proven safe, some paths are explored more than once.

## Optimal idea

Kahn's algorithm: count each course's unfinished prerequisites, start a queue with the courses whose count is 0, and when a course is taken decrement its dependants. All courses are taken exactly when there is no cycle. O(V + E).

## Dry run

Optimal solution on Example 2:

| course | prerequisites left |
|---|---|
| 0 | 1 |
| 1 | 1 |
| 2 | 1 |

No course starts at 0, so the queue is empty, 0 of 3 courses are taken, and the answer is `False`.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(V * E) | O(V) |
| Better | exponential worst case (no memo of safe courses) | O(V + E) |
| Optimal | O(V + E) | O(V + E) |

## Common pitfalls

- Reversing the direction of `[a, b]` (b comes first).
- Treating a course visited in an earlier DFS as a cycle; only the current path counts.
- Forgetting courses that have no prerequisites at all.

## Similar problems

- Course Schedule II
- Alien Dictionary
- Find Eventual Safe States
