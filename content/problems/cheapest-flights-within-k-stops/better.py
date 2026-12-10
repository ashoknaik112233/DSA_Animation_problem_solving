# Better: Bellman-Ford limited to k + 1 rounds
# Time: O(k * E)
# Space: O(n)


def solve(n, flights, src, dst, k):
    price = [float("inf")] * n
    price[src] = 0
    for _ in range(k + 1):
        nxt = price[:]
        for u, v, p in flights:
            if price[u] + p < nxt[v]:
                nxt[v] = price[u] + p
        price = nxt
    return -1 if price[dst] == float("inf") else price[dst]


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
