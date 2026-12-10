# Better: find the rotation point, then search one sorted part
# Time: O(log n), two binary searches
# Space: O(1)


def solve(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    pivot = lo
    if pivot > 0 and nums[0] <= target <= nums[pivot - 1]:
        lo, hi = 0, pivot - 1
    else:
        lo, hi = pivot, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


# ---- cases ----
cases = [{'input': {'nums': [10, 13, 17, 1, 4, 7], 'target': 4}, 'expected': 4},
 {'input': {'nums': [10, 13, 17, 1, 4, 7], 'target': 12}, 'expected': -1},
 {'input': {'nums': [3], 'target': 3}, 'expected': 0}]
