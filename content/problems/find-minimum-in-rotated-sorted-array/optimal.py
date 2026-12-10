# Optimal: binary search comparing with the right end
# Time: O(log n)
# Space: O(1)


def solve(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]


# ---- cases ----
cases = [{'input': {'nums': [15, 18, 22, 3, 7, 11]}, 'expected': 3},
 {'input': {'nums': [2, 4, 6, 8]}, 'expected': 2},
 {'input': {'nums': [5, 1]}, 'expected': 1}]
