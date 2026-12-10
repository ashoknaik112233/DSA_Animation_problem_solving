# Better: max-heap of counts + queue of cooling tasks
# Time: O(T log 26)
# Space: O(26)
import heapq
from collections import deque


def solve(tasks, n):
    counts = {}
    for t in tasks:
        counts[t] = counts.get(t, 0) + 1
    heap = [-c for c in counts.values()]
    heapq.heapify(heap)
    cooling = deque()
    time = 0
    while heap or cooling:
        time += 1
        if heap:
            left = heapq.heappop(heap) + 1
            if left:
                cooling.append((left, time + n))
        if cooling and cooling[0][1] == time:
            heapq.heappush(heap, cooling.popleft()[0])
    return time


# ---- cases ----
cases = [{'input': {'tasks': ['A', 'A', 'A', 'B', 'B', 'C'], 'n': 2}, 'expected': 7},
 {'input': {'tasks': ['A', 'B', 'A'], 'n': 0}, 'expected': 3},
 {'input': {'tasks': ['X', 'X', 'X', 'Y', 'Y', 'Y'], 'n': 3}, 'expected': 10}]
