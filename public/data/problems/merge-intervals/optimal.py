# Optimal: sort in place, merge in place with a write pointer
# Time: O(n log n)
# Space: O(1) extra besides the sort


def solve(intervals):
    intervals.sort()
    w = 0
    for lo, hi in intervals[1:]:
        if lo <= intervals[w][1]:
            intervals[w][1] = max(intervals[w][1], hi)
        else:
            w += 1
            intervals[w] = [lo, hi]
    del intervals[w + 1:]
    return intervals


# ---- cases ----
cases = [{'input': {'intervals': [[5, 7], [1, 4], [2, 3], [6, 9]]}, 'expected': [[1, 4], [5, 9]]},
 {'input': {'intervals': [[1, 4], [4, 5]]}, 'expected': [[1, 5]]},
 {'input': {'intervals': [[2, 2]]}, 'expected': [[2, 2]]}]
