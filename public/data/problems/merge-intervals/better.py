# Better: sort, then sweep into a new list
# Time: O(n log n)
# Space: O(n)


def solve(intervals):
    out = []
    for lo, hi in sorted(intervals):
        if out and lo <= out[-1][1]:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return out


# ---- cases ----
cases = [{'input': {'intervals': [[5, 7], [1, 4], [2, 3], [6, 9]]}, 'expected': [[1, 4], [5, 9]]},
 {'input': {'intervals': [[1, 4], [4, 5]]}, 'expected': [[1, 5]]},
 {'input': {'intervals': [[2, 2]]}, 'expected': [[2, 2]]}]
