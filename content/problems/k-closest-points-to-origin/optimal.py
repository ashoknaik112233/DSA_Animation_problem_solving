# Optimal: quickselect on squared distances
# Time: O(n) on average
# Space: O(1) extra (in-place partition)


def solve(points, k):
    pts = [list(p) for p in points]
    dist = lambda p: p[0] * p[0] + p[1] * p[1]
    lo, hi = 0, len(pts) - 1
    while lo < hi:
        pivot = dist(pts[hi])
        store = lo
        for i in range(lo, hi):
            if dist(pts[i]) < pivot:
                pts[i], pts[store] = pts[store], pts[i]
                store += 1
        pts[store], pts[hi] = pts[hi], pts[store]
        if store == k - 1:
            break
        if store < k - 1:
            lo = store + 1
        else:
            hi = store - 1
    return pts[:k]


# ---- cases ----
def normalize(value):
    return sorted(map(tuple, value))


cases = [{'input': {'points': [[3, 3], [5, -1], [-2, 4], [1, 1]], 'k': 2}, 'expected': [[1, 1], [3, 3]]},
 {'input': {'points': [[0, 2], [2, 0]], 'k': 2}, 'expected': [[0, 2], [2, 0]]},
 {'input': {'points': [[-4, 0], [6, 6], [1, -2]], 'k': 1}, 'expected': [[1, -2]]}]
