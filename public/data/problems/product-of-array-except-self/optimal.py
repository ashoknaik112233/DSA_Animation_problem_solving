# Optimal: left products in the output, right product in one variable
# Time: O(n)
# Space: O(1) extra (output not counted)


def solve(nums):
    n = len(nums)
    answer = [1] * n
    for i in range(1, n):
        answer[i] = answer[i - 1] * nums[i - 1]
    right = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= right
        right *= nums[i]
    return answer


# ---- cases ----
cases = [
    {"input": {"nums": [2, 3, 5, 4]}, "expected": [60, 40, 24, 30]},
    {"input": {"nums": [3, -2, 0, 1, 5]}, "expected": [0, 0, -30, 0, 0]},
    {"input": {"nums": [1, 6, 2]}, "expected": [12, 2, 6]},
]
