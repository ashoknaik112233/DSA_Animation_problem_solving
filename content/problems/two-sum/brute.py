# Brute force: check every pair of positions
# Time: O(n^2)
# Space: O(1)


def solve(nums, target):
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []


# ---- cases ----
def normalize(pair):
    return sorted(pair)


cases = [
    {"input": {"nums": [10, 3, 17, 8, 1, 14, 21, 6], "target": 7}, "expected": [4, 7]},
    {"input": {"nums": [4, 9, 1, 6], "target": 7}, "expected": [2, 3]},
        {"input": {"nums": [-3, 4, 3, 90], "target": 0}, "expected": [0, 2]},
]
