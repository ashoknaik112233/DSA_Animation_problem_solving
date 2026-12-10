# Brute force: compare every pair of positions
# Time: O(n^2)
# Space: O(1)


def solve(nums):
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] == nums[j]:
                return nums[i]
    return -1


# ---- cases ----
cases = [{'input': {'nums': [2, 5, 1, 4, 3, 5]}, 'expected': 5},
 {'input': {'nums': [1, 1]}, 'expected': 1},
 {'input': {'nums': [3, 3, 3, 1]}, 'expected': 3}]
