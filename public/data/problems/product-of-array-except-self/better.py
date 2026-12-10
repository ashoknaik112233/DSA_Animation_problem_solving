# Better: prefix products and suffix products in separate arrays
# Time: O(n)
# Space: O(n) extra


def solve(nums):
    n = len(nums)
    prefix = [1] * n
    suffix = [1] * n
    for i in range(1, n):
        prefix[i] = prefix[i - 1] * nums[i - 1]
    for i in range(n - 2, -1, -1):
        suffix[i] = suffix[i + 1] * nums[i + 1]
    answer = [0] * n
    for i in range(n):
        answer[i] = prefix[i] * suffix[i]
    return answer


# ---- cases ----
cases = [
    {"input": {"nums": [2, 3, 5, 4]}, "expected": [60, 40, 24, 30]},
    {"input": {"nums": [3, -2, 0, 1, 5]}, "expected": [0, 0, -30, 0, 0]},
    {"input": {"nums": [1, 6, 2]}, "expected": [12, 2, 6]},
]
