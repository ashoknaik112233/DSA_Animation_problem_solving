# Optimal: Kahn's algorithm
# Time: O(V + E)
# Space: O(V + E)
from collections import deque


def solve(numCourses, prerequisites):
    unlocks = [[] for _ in range(numCourses)]
    left = [0] * numCourses
    for a, b in prerequisites:
        unlocks[b].append(a)
        left[a] += 1
    queue = deque(c for c in range(numCourses) if left[c] == 0)
    order = []
    while queue:
        course = queue.popleft()
        order.append(course)
        for nxt in unlocks[course]:
            left[nxt] -= 1
            if left[nxt] == 0:
                queue.append(nxt)
    return order if len(order) == numCourses else []


# ---- cases ----
cases = [{'input': {'numCourses': 4, 'prerequisites': [[1, 0], [2, 0], [3, 1], [3, 2], [2, 1]]},
  'expected': [0, 1, 2, 3]},
 {'input': {'numCourses': 2, 'prerequisites': [[0, 1], [1, 0]]}, 'expected': []},
 {'input': {'numCourses': 1, 'prerequisites': []}, 'expected': [0]}]
