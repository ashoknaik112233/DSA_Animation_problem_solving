# Better: LIS-style DP over intervals sorted by start
# Time: O(n^2)
# Space: O(n)


def solve(intervals):
    ivs = sorted(intervals)
    keep = [1] * len(ivs)
    for i in range(len(ivs)):
        for j in range(i):
            if ivs[j][1] <= ivs[i][0] and keep[j] + 1 > keep[i]:
                keep[i] = keep[j] + 1
    return len(ivs) - max(keep)


# ---- cases ----
cases = [{'input': {'intervals': [[1, 4], [2, 3], [3, 5], [6, 7]]}, 'expected': 1},
 {'input': {'intervals': [[1, 2], [1, 2], [1, 2]]}, 'expected': 2},
 {'input': {'intervals': [[1, 2], [3, 4]]}, 'expected': 0}]
