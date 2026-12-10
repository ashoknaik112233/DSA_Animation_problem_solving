# Better: fix the start, extend the end with a running sum
# Time: O(n^2)
# Space: O(1)


def solve(nums):
    n = len(nums)
    best = nums[0]
    for i in range(n):
        total = 0
        for j in range(i, n):
            total += nums[j]
            best = max(best, total)
    return best


# ---- cases ----
cases = [
    {"input": {"nums": [3, -4, 5, -1, 2, -6, 4]}, "expected": 6},
    {"input": {"nums": [-8, -3, -5]}, "expected": -3},
    {"input": {"nums": [2, 2, -1, 3]}, "expected": 6},
]
