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
    {"input": {"nums": [-7, -2, 0, 4, 9, 15, 21, 30], "target": 21}, "expected": 6},
    {"input": {"nums": [1, 3, 5, 8], "target": 6}, "expected": -1},
    {"input": {"nums": [11], "target": 11}, "expected": 0},
]
