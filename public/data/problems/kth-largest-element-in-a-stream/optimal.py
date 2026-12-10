# Optimal: min-heap of the k largest scores
# Time: O(log k) per add
# Space: O(k)
import heapq


def solve(k, nums, adds):
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    out = []
    for x in adds:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
        out.append(heap[0])
    return out


# ---- cases ----
cases = [{'input': {'k': 3, 'nums': [4, 5, 8, 2], 'adds': [3, 5, 10, 9, 4]}, 'expected': [4, 5, 5, 8, 8]},
 {'input': {'k': 1, 'nums': [], 'adds': [-3, -2, -4]}, 'expected': [-3, -2, -2]},
 {'input': {'k': 2, 'nums': [0], 'adds': [-1, 1]}, 'expected': [-1, 0]}]
