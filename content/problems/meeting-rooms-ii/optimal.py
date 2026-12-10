# Optimal: sweep sorted starts against sorted ends
# Time: O(n log n)
# Space: O(n)


def solve(intervals):
    starts = sorted(s for s, e in intervals)
    ends = sorted(e for s, e in intervals)
    rooms = best = 0
    j = 0
    for s in starts:
        while ends[j] <= s:
            rooms -= 1
            j += 1
        rooms += 1
        best = max(best, rooms)
    return best


# ---- cases ----
cases = [{'input': {'intervals': [[1, 5], [2, 6], [4, 9], [7, 8]]}, 'expected': 3},
 {'input': {'intervals': [[3, 4]]}, 'expected': 1},
 {'input': {'intervals': [[1, 3], [3, 5]]}, 'expected': 1}]
