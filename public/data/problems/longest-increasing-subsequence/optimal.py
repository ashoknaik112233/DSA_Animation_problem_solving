# Optimal: smallest tail per length + binary search
# Time: O(n log n)
# Space: O(n)
from bisect import bisect_left


def solve(nums):
    tails = []
    for x in nums:
        k = bisect_left(tails, x)
        if k == len(tails):
            tails.append(x)
        else:
            tails[k] = x
    return len(tails)


# ---- cases ----
cases = [{'input': {'nums': [4, 10, 4, 3, 8, 9]}, 'expected': 3},
 {'input': {'nums': [7, 7, 7]}, 'expected': 1},
 {'input': {'nums': [1, 2, 3]}, 'expected': 3}]
