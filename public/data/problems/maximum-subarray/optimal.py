# Optimal: Kadane's algorithm
# Time: O(n)
# Space: O(1)


def solve(nums):
    current = best = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best


# ---- cases ----
cases = [
    {"input": {"nums": [3, -4, 5, -1, 2, -6, 4]}, "expected": 6},
    {"input": {"nums": [-8, -3, -5]}, "expected": -3},
    {"input": {"nums": [2, 2, -1, 3]}, "expected": 6},
]
