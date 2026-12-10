# Optimal: track the largest and smallest product ending here
# Time: O(n)
# Space: O(1)


def solve(nums):
    hi = lo = best = nums[0]
    for x in nums[1:]:
        hi, lo = max(x, hi * x, lo * x), min(x, hi * x, lo * x)
        best = max(best, hi)
    return best


# ---- cases ----
cases = [{'input': {'nums': [-1, 4, -3, 0, 5]}, 'expected': 12},
 {'input': {'nums': [-2]}, 'expected': -2},
 {'input': {'nums': [0, -3, -2]}, 'expected': 6}]
