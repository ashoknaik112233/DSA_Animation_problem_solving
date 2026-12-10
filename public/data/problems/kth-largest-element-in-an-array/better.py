# Better: min-heap of the k largest values
# Time: O(n log k)
# Space: O(k)
import heapq


def solve(nums, k):
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


# ---- cases ----
cases = [{'input': {'nums': [7, 2, 9, 4, 9, 1], 'k': 2}, 'expected': 9},
 {'input': {'nums': [5, 3, 8, 6], 'k': 4}, 'expected': 3},
 {'input': {'nums': [-1], 'k': 1}, 'expected': -1}]
