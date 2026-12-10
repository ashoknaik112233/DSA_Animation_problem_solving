# Optimal: before / overlapping / after in one scan
# Time: O(n)
# Space: O(n) for the output


def solve(intervals, newInterval):
    lo, hi = newInterval
    out = []
    i, n = 0, len(intervals)
    while i < n and intervals[i][1] < lo:
        out.append(intervals[i])
        i += 1
    while i < n and intervals[i][0] <= hi:
        lo = min(lo, intervals[i][0])
        hi = max(hi, intervals[i][1])
        i += 1
    out.append([lo, hi])
    out.extend(intervals[i:])
    return out


# ---- cases ----
cases = [{'input': {'intervals': [[1, 2], [4, 5], [8, 10]], 'newInterval': [3, 6]},
  'expected': [[1, 2], [3, 6], [8, 10]]},
 {'input': {'intervals': [], 'newInterval': [4, 7]}, 'expected': [[4, 7]]},
 {'input': {'intervals': [[1, 5]], 'newInterval': [2, 3]}, 'expected': [[1, 5]]}]
