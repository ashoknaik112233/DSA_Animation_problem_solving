# Better: counter of points, try each distinct point as the diagonal
# Time: O(distinct points) per count
# Space: O(n)
from collections import Counter


def solve(ops, args):
    count = Counter()
    out = []
    for op, (x, y) in zip(ops, args):
        if op == "add":
            count[(x, y)] += 1
            out.append(None)
            continue
        total = 0
        for (px, py), k in count.items():
            if abs(px - x) == abs(py - y) and px != x:
                total += k * count[(x, py)] * count[(px, y)]
        out.append(total)
    return out


# ---- cases ----
cases = [{'input': {'ops': ['add', 'add', 'add', 'count', 'count', 'add', 'count'],
            'args': [[1, 1], [1, 3], [3, 1], [3, 3], [2, 2], [3, 1], [3, 3]]},
  'expected': [None, None, None, 1, 0, None, 2]},
 {'input': {'ops': ['count'], 'args': [[0, 0]]}, 'expected': [0]},
 {'input': {'ops': ['add', 'add', 'add', 'count'], 'args': [[0, 0], [0, 2], [2, 0], [2, 0]]},
  'expected': [None, None, None, 0]}]
