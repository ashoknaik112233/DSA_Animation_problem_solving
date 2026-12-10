# Brute force: append, sort and merge everything
# Time: O(n log n)
# Space: O(n)


def solve(intervals, newInterval):
    all_iv = sorted(intervals + [newInterval])
    out = []
    for lo, hi in all_iv:
        if out and lo <= out[-1][1]:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return out


# ---- cases ----
cases = [{'input': {'intervals': [[1, 2], [4, 5], [8, 10]], 'newInterval': [3, 6]},
  'expected': [[1, 2], [3, 6], [8, 10]]},
 {'input': {'intervals': [], 'newInterval': [4, 7]}, 'expected': [[4, 7]]},
 {'input': {'intervals': [[1, 5]], 'newInterval': [2, 3]}, 'expected': [[1, 5]]}]
