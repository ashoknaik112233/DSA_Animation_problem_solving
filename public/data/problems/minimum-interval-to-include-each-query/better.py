# Better: intervals sorted by size, stop at the first that contains the query
# Time: O(n log n + n * q)
# Space: O(n + q)


def solve(intervals, queries):
    by_size = sorted(intervals, key=lambda iv: iv[1] - iv[0])
    out = []
    for q in queries:
        answer = -1
        for lo, hi in by_size:
            if lo <= q <= hi:
                answer = hi - lo + 1
                break
        out.append(answer)
    return out


# ---- cases ----
cases = [{'input': {'intervals': [[2, 5], [1, 8], [6, 7]], 'queries': [3, 6, 9, 1]},
  'expected': [4, 2, -1, 8]},
 {'input': {'intervals': [[5, 5]], 'queries': [5]}, 'expected': [1]},
 {'input': {'intervals': [[1, 2]], 'queries': [3]}, 'expected': [-1]}]
