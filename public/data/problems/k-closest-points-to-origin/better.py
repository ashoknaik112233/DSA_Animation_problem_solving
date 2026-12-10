# Better: max-heap holding the k closest so far
# Time: O(n log k)
# Space: O(k)
import heapq


def solve(points, k):
    heap = []
    for x, y in points:
        d = x * x + y * y
        heapq.heappush(heap, (-d, x, y))
        if len(heap) > k:
            heapq.heappop(heap)
    return [[x, y] for _, x, y in heap]


# ---- cases ----
def normalize(value):
    return sorted(map(tuple, value))


cases = [{'input': {'points': [[3, 3], [5, -1], [-2, 4], [1, 1]], 'k': 2}, 'expected': [[1, 1], [3, 3]]},
 {'input': {'points': [[0, 2], [2, 0]], 'k': 2}, 'expected': [[0, 2], [2, 0]]},
 {'input': {'points': [[-4, 0], [6, 6], [1, -2]], 'k': 1}, 'expected': [[1, -2]]}]
