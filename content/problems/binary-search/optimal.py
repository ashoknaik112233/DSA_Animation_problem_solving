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
    {"input": {"nums": [-7, -2, 0, 4, 9, 15, 21, 30], "target": 21}, "expected": 6},
    {"input": {"nums": [1, 3, 5, 8], "target": 6}, "expected": -1},
    {"input": {"nums": [11], "target": 11}, "expected": 0},
]
