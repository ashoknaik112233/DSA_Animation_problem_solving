# Optimal: quickselect around index n - k
# Time: O(n) on average
# Space: O(1) extra


def solve(nums, k):
    arr = list(nums)
    target = len(arr) - k
    lo, hi = 0, len(arr) - 1
    while True:
        pivot = arr[hi]
        store = lo
        for i in range(lo, hi):
            if arr[i] < pivot:
                arr[i], arr[store] = arr[store], arr[i]
                store += 1
        arr[store], arr[hi] = arr[hi], arr[store]
        if store == target:
            return arr[store]
        if store < target:
            lo = store + 1
        else:
            hi = store - 1


# ---- cases ----
cases = [{'input': {'nums': [7, 2, 9, 4, 9, 1], 'k': 2}, 'expected': 9},
 {'input': {'nums': [5, 3, 8, 6], 'k': 4}, 'expected': 3},
 {'input': {'nums': [-1], 'k': 1}, 'expected': -1}]
