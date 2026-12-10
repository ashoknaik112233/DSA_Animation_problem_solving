# Better: compare every pair of meetings
# Time: O(n^2)
# Space: O(1)


def solve(intervals):
    for i in range(len(intervals)):
        for j in range(i + 1, len(intervals)):
            a, b = intervals[i], intervals[j]
            if a[0] < b[1] and b[0] < a[1]:
                return False
    return True


# ---- cases ----
cases = [{'input': {'intervals': [[7, 10], [2, 4]]}, 'expected': True},
 {'input': {'intervals': [[1, 5], [4, 8]]}, 'expected': False},
 {'input': {'intervals': []}, 'expected': True}]
