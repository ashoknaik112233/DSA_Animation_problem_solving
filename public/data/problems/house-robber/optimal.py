# Optimal: one pass with two running totals
# Time: O(n)
# Space: O(1)


def solve(nums):
    prev2 = prev = 0
    for x in nums:
        prev2, prev = prev, max(prev, prev2 + x)
    return prev


# ---- cases ----
cases = [{'input': {'nums': [6, 1, 2, 8, 3]}, 'expected': 14},
 {'input': {'nums': [5]}, 'expected': 5},
 {'input': {'nums': [3, 10, 3, 1, 10]}, 'expected': 20}]
