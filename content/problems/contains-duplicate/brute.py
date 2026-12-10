# Brute force: compare every pair
# Time: O(n^2)
# Space: O(1)


def solve(nums):
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] == nums[j]:
                return True
    return False


# ---- cases ----
cases = [
    {"input": {"nums": [8, 3, 5, 1, 9, 5]}, "expected": True},
    {"input": {"nums": [2, 7, 4, 6]}, "expected": False},
    {"input": {"nums": [0, -1, 0]}, "expected": True},
]
