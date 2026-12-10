# Better: binary-search the partner of each value
# Time: O(n log n)
# Space: O(1)


def solve(numbers, target):
    n = len(numbers)
    for i in range(n):
        need = target - numbers[i]
        lo, hi = i + 1, n - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if numbers[mid] == need:
                return [i + 1, mid + 1]
            if numbers[mid] < need:
                lo = mid + 1
            else:
                hi = mid - 1
    return []


# ---- cases ----
cases = [{'input': {'numbers': [1, 3, 4, 6, 8, 11, 15], 'target': 14}, 'expected': [2, 6]},
 {'input': {'numbers': [-4, 0, 5], 'target': 1}, 'expected': [1, 3]},
 {'input': {'numbers': [2, 2, 7], 'target': 4}, 'expected': [1, 2]}]
