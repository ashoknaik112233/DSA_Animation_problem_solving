# Optimal: iterative binary search
# Time: O(log n)
# Space: O(1)


def solve(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


# ---- cases ----
cases = [
    {"input": {"nums": [-9, -7, -4, -2, 0, 3, 4, 8, 11, 15, 19, 21, 26, 30, 34, 40], "target": 34}, "expected": 14},
    {"input": {"nums": [1, 3, 5, 8], "target": 6}, "expected": -1},
    {"input": {"nums": [11], "target": 11}, "expected": 0},
]
