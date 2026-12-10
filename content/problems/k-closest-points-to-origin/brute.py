# Brute force: sort every point by distance
# Time: O(n log n)
# Space: O(n)


def solve(points, k):
    ordered = sorted(points, key=lambda p: p[0] * p[0] + p[1] * p[1])
    return ordered[:k]


# ---- cases ----
def normalize(value):
    return sorted(map(tuple, value))


cases = [{'input': {'points': [[3, 3], [5, -1], [-2, 4], [1, 1]], 'k': 2}, 'expected': [[1, 1], [3, 3]]},
 {'input': {'points': [[0, 2], [2, 0]], 'k': 2}, 'expected': [[0, 2], [2, 0]]},
 {'input': {'points': [[-4, 0], [6, 6], [1, -2]], 'k': 1}, 'expected': [[1, -2]]}]
