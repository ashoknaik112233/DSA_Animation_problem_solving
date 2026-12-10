# Brute force: linear scan
# Time: O(n)
# Space: O(1)


def solve(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1


# ---- cases ----
cases = [
    {"input": {"nums": [-9, -7, -4, -2, 0, 3, 4, 8, 11, 15, 19, 21, 26, 30, 34, 40], "target": 34}, "expected": 14},
    {"input": {"nums": [1, 3, 5, 8], "target": 6}, "expected": -1},
    {"input": {"nums": [11], "target": 11}, "expected": 0},
]
