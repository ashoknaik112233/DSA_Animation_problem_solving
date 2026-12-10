## Intuition

A valid order is a **topological order** of the prerequisite graph: every course appears after all of its prerequisites. Taking ready courses one at a time produces one.

## Brute force idea

Repeat rounds: scan the courses and take any course whose prerequisites are all in the order already. Each round rescans the prerequisite list: O(V·E).

## Better idea

DFS: a course is appended to the order only after all its prerequisites are appended (post-order). Three states (unseen, on the path, finished) detect cycles. O(V + E).

## Optimal idea

Kahn's algorithm: a queue of courses with no unfinished prerequisites; append each one taken, then unlock its dependants. If fewer than `numCourses` are taken, there is a cycle. O(V + E).

## Dry run

Optimal solution on Example 1:

| take | unlocks | queue after |
|---|---|---|
| 0 | 1 (2 still needs 1) | [1] |
| 1 | 2, 3 still needs 2 | [2] |
| 2 | 3 | [3] |
| 3 | – | [] |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(V * E) | O(V) |
| Better | O(V + E) | O(V + E) |
| Optimal | O(V + E) | O(V + E) |

## Common pitfalls

- Returning a partial order when there is a cycle.
- Appending a course before its prerequisites in DFS (pre-order instead of post-order).
- Mixing up which side of `[a, b]` comes first.

## Similar problems

- Course Schedule
- Alien Dictionary
- Parallel Courses
