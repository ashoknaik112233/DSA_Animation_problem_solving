# Optimal: group by column, try squares on both sides
# Time: O(points in the query's column) per count
# Space: O(n)
from collections import Counter, defaultdict


def solve(ops, args):
    count = Counter()
    column = defaultdict(Counter)
    out = []
    for op, (x, y) in zip(ops, args):
        if op == "add":
            count[(x, y)] += 1
            column[x][y] += 1
            out.append(None)
            continue
        total = 0
        for py, k in column[x].items():
            side = py - y
            if side == 0:
                continue
            for px in (x + side, x - side):
                total += k * count[(px, y)] * count[(px, py)]
        out.append(total)
    return out


# ---- cases ----
cases = [{'input': {'ops': ['add', 'add', 'add', 'count', 'count', 'add', 'count'],
            'args': [[1, 1], [1, 3], [3, 1], [3, 3], [2, 2], [3, 1], [3, 3]]},
  'expected': [None, None, None, 1, 0, None, 2]},
 {'input': {'ops': ['count'], 'args': [[0, 0]]}, 'expected': [0]},
 {'input': {'ops': ['add', 'add', 'add', 'count'], 'args': [[0, 0], [0, 2], [2, 0], [2, 0]]},
  'expected': [None, None, None, 0]}]
