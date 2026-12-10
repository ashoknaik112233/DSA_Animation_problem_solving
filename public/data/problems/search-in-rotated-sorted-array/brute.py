# Brute force: scan every index
# Time: O(n)
# Space: O(1)


def solve(nums, target):
    for i, x in enumerate(nums):
        if x == target:
            return i
    return -1


# ---- cases ----
cases = [{'input': {'nums': [10, 13, 17, 1, 4, 7], 'target': 4}, 'expected': 4},
 {'input': {'nums': [10, 13, 17, 1, 4, 7], 'target': 12}, 'expected': -1},
 {'input': {'nums': [3], 'target': 3}, 'expected': 0}]
