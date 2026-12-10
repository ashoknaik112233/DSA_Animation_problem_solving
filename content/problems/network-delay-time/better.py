# Better: Dijkstra with an O(n) scan for the closest node
# Time: O(n^2 + E)
# Space: O(n + E)


def solve(times, n, k):
    adj = [[] for _ in range(n + 1)]
    for u, v, w in times:
        adj[u].append((v, w))
    dist = [float("inf")] * (n + 1)
    dist[k] = 0
    done = [False] * (n + 1)
    for _ in range(n):
        cur = min((i for i in range(1, n + 1) if not done[i]), key=lambda i: dist[i])
        if dist[cur] == float("inf"):
            return -1
        done[cur] = True
        for v, w in adj[cur]:
            if dist[cur] + w < dist[v]:
                dist[v] = dist[cur] + w
    return max(dist[1:])


# ---- cases ----
cases = [{'input': {'times': [[1, 2, 4], [1, 3, 1], [3, 2, 2], [2, 4, 1]], 'n': 4, 'k': 1}, 'expected': 4},
 {'input': {'times': [[1, 2, 1]], 'n': 2, 'k': 2}, 'expected': -1},
 {'input': {'times': [[1, 2, 5]], 'n': 2, 'k': 1}, 'expected': 5}]
