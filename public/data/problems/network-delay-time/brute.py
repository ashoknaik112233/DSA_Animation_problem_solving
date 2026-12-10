# Brute force: Bellman-Ford, relax every edge n - 1 times
# Time: O(n * E)
# Space: O(n)


def solve(times, n, k):
    dist = [float("inf")] * (n + 1)
    dist[k] = 0
    for _ in range(n - 1):
        for u, v, w in times:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    worst = max(dist[1:])
    return -1 if worst == float("inf") else worst


# ---- cases ----
cases = [{'input': {'times': [[1, 2, 4], [1, 3, 1], [3, 2, 2], [2, 4, 1]], 'n': 4, 'k': 1}, 'expected': 4},
 {'input': {'times': [[1, 2, 1]], 'n': 2, 'k': 2}, 'expected': -1},
 {'input': {'times': [[1, 2, 5]], 'n': 2, 'k': 1}, 'expected': 5}]
