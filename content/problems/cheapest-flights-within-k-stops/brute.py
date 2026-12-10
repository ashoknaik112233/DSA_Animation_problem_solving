# Brute force: DFS over every route with at most k + 1 flights
# Time: O(n^(k+1)) in the worst case
# Space: O(k)


def solve(n, flights, src, dst, k):
    adj = [[] for _ in range(n)]
    for u, v, p in flights:
        adj[u].append((v, p))
    best = float("inf")

    def fly(city, cost, legs):
        nonlocal best
        if city == dst:
            best = min(best, cost)
            return
        if legs == k + 1:
            return
        for v, p in adj[city]:
            fly(v, cost + p, legs + 1)

    fly(src, 0, 0)
    return -1 if best == float("inf") else best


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
