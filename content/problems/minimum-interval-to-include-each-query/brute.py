# Brute force: scan every interval for every query
# Time: O(n * q)
# Space: O(q)


def solve(intervals, queries):
    out = []
    for q in queries:
        best = -1
        for lo, hi in intervals:
            if lo <= q <= hi:
                size = hi - lo + 1
                if best == -1 or size < best:
                    best = size
        out.append(best)
    return out


# ---- cases ----
cases = [{'input': {'intervals': [[2, 5], [1, 8], [6, 7]], 'queries': [3, 6, 9, 1]},
  'expected': [4, 2, -1, 8]},
 {'input': {'intervals': [[5, 5]], 'queries': [5]}, 'expected': [1]},
 {'input': {'intervals': [[1, 2]], 'queries': [3]}, 'expected': [-1]}]
