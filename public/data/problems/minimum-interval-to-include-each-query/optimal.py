# Optimal: sorted queries + heap of open intervals by size
# Time: O((n + q) log n)
# Space: O(n + q)
import heapq


def solve(intervals, queries):
    ivs = sorted(intervals)
    heap = []
    answer = {}
    i = 0
    for q in sorted(set(queries)):
        while i < len(ivs) and ivs[i][0] <= q:
            lo, hi = ivs[i]
            heapq.heappush(heap, (hi - lo + 1, hi))
            i += 1
        while heap and heap[0][1] < q:
            heapq.heappop(heap)
        answer[q] = heap[0][0] if heap else -1
    return [answer[q] for q in queries]


# ---- cases ----
cases = [{'input': {'intervals': [[2, 5], [1, 8], [6, 7]], 'queries': [3, 6, 9, 1]},
  'expected': [4, 2, -1, 8]},
 {'input': {'intervals': [[5, 5]], 'queries': [5]}, 'expected': [1]},
 {'input': {'intervals': [[1, 2]], 'queries': [3]}, 'expected': [-1]}]
