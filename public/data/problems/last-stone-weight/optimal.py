# Optimal: max-heap (negated values in a min-heap)
# Time: O(n log n)
# Space: O(n)
import heapq


def solve(stones):
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        y = -heapq.heappop(heap)
        x = -heapq.heappop(heap)
        if y != x:
            heapq.heappush(heap, -(y - x))
    return -heap[0] if heap else 0


# ---- cases ----
cases = [{'input': {'stones': [3, 7, 2, 8, 1]}, 'expected': 1},
 {'input': {'stones': [4, 4]}, 'expected': 0},
 {'input': {'stones': [9]}, 'expected': 9}]
