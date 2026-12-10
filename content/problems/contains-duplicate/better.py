# Better: sort a copy so equal values sit side by side
# Time: O(n log n)
# Space: O(n)


def solve(nums):
    arr = sorted(nums)
    for i in range(1, len(arr)):
        if arr[i] == arr[i - 1]:
            return True
    return False


# ---- cases ----
cases = [
    {"input": {"nums": [8, 3, 5, 1, 9, 5]}, "expected": True},
    {"input": {"nums": [2, 7, 4, 6]}, "expected": False},
    {"input": {"nums": [0, -1, 0]}, "expected": True},
]
