# Optimal: Kahn's algorithm (count remaining prerequisites)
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
    taken = 0
    while queue:
        course = queue.popleft()
        taken += 1
        for nxt in unlocks[course]:
            left[nxt] -= 1
            if left[nxt] == 0:
                queue.append(nxt)
    return taken == numCourses


# ---- cases ----
cases = [{'input': {'numCourses': 4, 'prerequisites': [[1, 0], [2, 1], [3, 2]]}, 'expected': True},
 {'input': {'numCourses': 3, 'prerequisites': [[0, 1], [1, 2], [2, 0]]}, 'expected': False},
 {'input': {'numCourses': 2, 'prerequisites': []}, 'expected': True}]
