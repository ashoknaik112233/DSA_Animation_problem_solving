# Better: Kruskal - sort all edges, join with union-find
# Time: O(n^2 log n)
# Space: O(n^2)


def solve(points):
    n = len(points)
    edges = sorted(
        (abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1]), i, j)
        for i in range(n) for j in range(i + 1, n)
    )
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total, joined = 0, 0
    for d, i, j in edges:
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[ri] = rj
            total += d
            joined += 1
            if joined == n - 1:
                break
    return total


# ---- cases ----
cases = [{'input': {'points': [[0, 0], [1, 4], [5, 1], [6, 6]]}, 'expected': 17},
 {'input': {'points': [[3, 3]]}, 'expected': 0},
 {'input': {'points': [[0, 0], [0, 3], [4, 0]]}, 'expected': 7}]
