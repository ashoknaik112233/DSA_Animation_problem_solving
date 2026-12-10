# Better: recursive binary search
# Time: O(log n)
# Space: O(log n)  (call stack)


def solve(nums, target):
    def search(lo, hi):
        if lo > hi:
            return -1
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            return search(mid + 1, hi)
        return search(lo, mid - 1)

    return search(0, len(nums) - 1)


# ---- cases ----
cases = [
    {"input": {"nums": [-9, -7, -4, -2, 0, 3, 4, 8, 11, 15, 19, 21, 26, 30, 34, 40], "target": 34}, "expected": 14},
    {"input": {"nums": [1, 3, 5, 8], "target": 6}, "expected": -1},
    {"input": {"nums": [11], "target": 11}, "expected": 0},
]
