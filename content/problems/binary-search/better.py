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
    {"input": {"nums": [-7, -2, 0, 4, 9, 15, 21, 30], "target": 21}, "expected": 6},
    {"input": {"nums": [1, 3, 5, 8], "target": 6}, "expected": -1},
    {"input": {"nums": [11], "target": 11}, "expected": 0},
]
