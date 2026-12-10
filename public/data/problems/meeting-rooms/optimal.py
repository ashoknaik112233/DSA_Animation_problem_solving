# Optimal: sort by start, compare neighbours
# Time: O(n log n)
# Space: O(1) extra


def solve(intervals):
    ivs = sorted(intervals)
    for i in range(1, len(ivs)):
        if ivs[i][0] < ivs[i - 1][1]:
            return False
    return True


# ---- cases ----
cases = [{'input': {'intervals': [[7, 10], [2, 4]]}, 'expected': True},
 {'input': {'intervals': [[1, 5], [4, 8]]}, 'expected': False},
 {'input': {'intervals': []}, 'expected': True}]
