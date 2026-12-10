# Brute force: multiply everything except position i, for every i
# Time: O(n^2)
# Space: O(1) extra


def solve(nums):
    n = len(nums)
    answer = [1] * n
    for i in range(n):
        for j in range(n):
            if j != i:
                answer[i] *= nums[j]
    return answer


# ---- cases ----
cases = [
    {"input": {"nums": [2, 3, 5, 4]}, "expected": [60, 40, 24, 30]},
    {"input": {"nums": [3, -2, 0, 1, 5]}, "expected": [0, 0, -30, 0, 0]},
    {"input": {"nums": [1, 6, 2]}, "expected": [12, 2, 6]},
]
