# Optimal: Dijkstra with a min-heap
# Time: O(E log n)
# Space: O(n + E)
import heapq


def solve(times, n, k):
    adj = [[] for _ in range(n + 1)]
    for u, v, w in times:
        adj[u].append((v, w))
    dist = {}
    heap = [(0, k)]
    while heap:
        d, cur = heapq.heappop(heap)
        if cur in dist:
            continue
        dist[cur] = d
        for v, w in adj[cur]:
            if v not in dist:
                heapq.heappush(heap, (d + w, v))
    return max(dist.values()) if len(dist) == n else -1


# ---- cases ----
cases = [{'input': {'times': [[1, 2, 4], [1, 3, 1], [3, 2, 2], [2, 4, 1]], 'n': 4, 'k': 1}, 'expected': 4},
 {'input': {'times': [[1, 2, 1]], 'n': 2, 'k': 2}, 'expected': -1},
 {'input': {'times': [[1, 2, 5]], 'n': 2, 'k': 1}, 'expected': 5}]
