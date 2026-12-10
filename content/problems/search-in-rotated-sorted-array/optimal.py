# Optimal: one binary search, always reason about the sorted half
# Time: O(log n)
# Space: O(1)


def solve(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


# ---- cases ----
cases = [{'input': {'nums': [10, 13, 17, 1, 4, 7], 'target': 4}, 'expected': 4},
 {'input': {'nums': [10, 13, 17, 1, 4, 7], 'target': 12}, 'expected': -1},
 {'input': {'nums': [3], 'target': 3}, 'expected': 0}]
