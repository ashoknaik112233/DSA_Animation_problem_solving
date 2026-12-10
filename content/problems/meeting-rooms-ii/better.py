# Better: min-heap of end times of rooms in use
# Time: O(n log n)
# Space: O(n)
import heapq


def solve(intervals):
    ends = []
    best = 0
    for start, end in sorted(intervals):
        if ends and ends[0] <= start:
            heapq.heappop(ends)
        heapq.heappush(ends, end)
        best = max(best, len(ends))
    return best


# ---- cases ----
cases = [{'input': {'intervals': [[1, 5], [2, 6], [4, 9], [7, 8]]}, 'expected': 3},
 {'input': {'intervals': [[3, 4]]}, 'expected': 1},
 {'input': {'intervals': [[1, 3], [3, 5]]}, 'expected': 1}]
