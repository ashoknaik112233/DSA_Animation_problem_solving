# Brute force: a list of points, scan it for every corner
# Time: O(n^2) per count
# Space: O(n)


def solve(ops, args):
    points = []
    out = []
    for op, (x, y) in zip(ops, args):
        if op == "add":
            points.append((x, y))
            out.append(None)
            continue
        total = 0
        for px, py in points:
            if abs(px - x) == abs(py - y) and px != x:
                total += points.count((x, py)) * points.count((px, y))
        out.append(total)
    return out


# ---- cases ----
cases = [{'input': {'ops': ['add', 'add', 'add', 'count', 'count', 'add', 'count'],
            'args': [[1, 1], [1, 3], [3, 1], [3, 3], [2, 2], [3, 1], [3, 3]]},
  'expected': [None, None, None, 1, 0, None, 2]},
 {'input': {'ops': ['count'], 'args': [[0, 0]]}, 'expected': [0]},
 {'input': {'ops': ['add', 'add', 'add', 'count'], 'args': [[0, 0], [0, 2], [2, 0], [2, 0]]},
  'expected': [None, None, None, 0]}]
