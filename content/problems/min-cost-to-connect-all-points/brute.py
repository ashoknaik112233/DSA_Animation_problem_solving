# Brute force: grow the tree, scanning every inside-outside pair each step
# Time: O(n^3)
# Space: O(n)


def solve(points):
    n = len(points)
    inside = {0}
    total = 0
    while len(inside) < n:
        best, pick = None, None
        for i in inside:
            for j in range(n):
                if j not in inside:
                    d = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                    if best is None or d < best:
                        best, pick = d, j
        inside.add(pick)
        total += best
    return total


# ---- cases ----
cases = [{'input': {'points': [[0, 0], [1, 4], [5, 1], [6, 6]]}, 'expected': 17},
 {'input': {'points': [[3, 3]]}, 'expected': 0},
 {'input': {'points': [[0, 0], [0, 3], [4, 0]]}, 'expected': 7}]
