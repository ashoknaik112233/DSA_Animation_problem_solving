# Better: stop at the first drop in order
# Time: O(n), stops early
# Space: O(1)


def solve(nums):
    for i in range(1, len(nums)):
        if nums[i] < nums[i - 1]:
            return nums[i]
    return nums[0]


# ---- cases ----
cases = [{'input': {'nums': [15, 18, 22, 3, 7, 11]}, 'expected': 3},
 {'input': {'nums': [2, 4, 6, 8]}, 'expected': 2},
 {'input': {'nums': [5, 1]}, 'expected': 1}]
