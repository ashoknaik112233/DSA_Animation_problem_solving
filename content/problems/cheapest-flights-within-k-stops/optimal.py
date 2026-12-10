# Optimal: heap ordered by price, tracking flights used
# Time: O(E * k * log(E * k)) worst case
# Space: O(n * k)
import heapq


def solve(n, flights, src, dst, k):
    adj = [[] for _ in range(n)]
    for u, v, p in flights:
        adj[u].append((v, p))
    fewest = [float("inf")] * n
    heap = [(0, src, 0)]
    while heap:
        cost, city, legs = heapq.heappop(heap)
        if city == dst:
            return cost
        if legs >= fewest[city] or legs == k + 1:
            continue
        fewest[city] = legs
        for v, p in adj[city]:
            heapq.heappush(heap, (cost + p, v, legs + 1))
    return -1


# ---- cases ----
cases = [{'input': {'n': 4,
            'flights': [[0, 1, 100], [1, 2, 100], [2, 3, 100], [0, 2, 500], [1, 3, 600]],
            'src': 0,
            'dst': 3,
            'k': 1},
  'expected': 600},
 {'input': {'n': 4,
            'flights': [[0, 1, 100], [1, 2, 100], [2, 3, 100], [0, 2, 500], [1, 3, 600]],
            'src': 0,
            'dst': 3,
            'k': 2},
  'expected': 300},
 {'input': {'n': 4,
            'flights': [[0, 1, 100], [1, 2, 100], [2, 3, 100], [0, 2, 500], [1, 3, 600]],
            'src': 0,
            'dst': 3,
            'k': 0},
  'expected': -1}]
