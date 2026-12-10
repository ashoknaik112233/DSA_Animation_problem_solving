# Optimal: deque of indices with decreasing values
# Time: O(n)
# Space: O(k)
from collections import deque


def solve(nums, k):
    window = deque()
    out = []
    for i, x in enumerate(nums):
        while window and nums[window[-1]] < x:
            window.pop()
        window.append(i)
        if window[0] <= i - k:
            window.popleft()
        if i >= k - 1:
            out.append(nums[window[0]])
    return out


# ---- cases ----
cases = [{'input': {'nums': [2, 6, -1, 3, 1, 4, 5, 0], 'k': 3}, 'expected': [6, 6, 3, 4, 5, 5]},
 {'input': {'nums': [7], 'k': 1}, 'expected': [7]},
 {'input': {'nums': [9, 8, 7, 6], 'k': 2}, 'expected': [9, 8, 7]}]
