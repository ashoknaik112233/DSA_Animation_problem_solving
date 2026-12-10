# Better: max-heap with lazy removal of old indices
# Time: O(n log n)
# Space: O(n)
import heapq


def solve(nums, k):
    heap = []
    out = []
    for i, x in enumerate(nums):
        heapq.heappush(heap, (-x, i))
        if i >= k - 1:
            while heap[0][1] <= i - k:
                heapq.heappop(heap)
            out.append(-heap[0][0])
    return out


# ---- cases ----
cases = [{'input': {'nums': [2, 6, -1, 3, 1, 4, 5, 0], 'k': 3}, 'expected': [6, 6, 3, 4, 5, 5]},
 {'input': {'nums': [7], 'k': 1}, 'expected': [7]},
 {'input': {'nums': [9, 8, 7, 6], 'k': 2}, 'expected': [9, 8, 7]}]
