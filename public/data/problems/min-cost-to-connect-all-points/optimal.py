# Optimal: Prim's algorithm for a dense graph
# Time: O(n^2)
# Space: O(n)


def solve(points):
    n = len(points)
    best = [float("inf")] * n
    best[0] = 0
    done = [False] * n
    total = 0
    for _ in range(n):
        cur = min((i for i in range(n) if not done[i]), key=lambda i: best[i])
        done[cur] = True
        total += best[cur]
        x, y = points[cur]
        for j in range(n):
            if not done[j]:
                d = abs(x - points[j][0]) + abs(y - points[j][1])
                if d < best[j]:
                    best[j] = d
    return total


# ---- cases ----
cases = [{'input': {'points': [[0, 0], [1, 4], [5, 1], [6, 6]]}, 'expected': 17},
 {'input': {'points': [[3, 3]]}, 'expected': 0},
 {'input': {'points': [[0, 0], [0, 3], [4, 0]]}, 'expected': 7}]
