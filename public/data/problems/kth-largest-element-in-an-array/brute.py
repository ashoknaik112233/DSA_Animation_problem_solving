# Brute force: sort and index
# Time: O(n log n)
# Space: O(n)


def solve(nums, k):
    ordered = sorted(nums)
    return ordered[len(ordered) - k]


# ---- cases ----
cases = [{'input': {'nums': [7, 2, 9, 4, 9, 1], 'k': 2}, 'expected': 9},
 {'input': {'nums': [5, 3, 8, 6], 'k': 4}, 'expected': 3},
 {'input': {'nums': [-1], 'k': 1}, 'expected': -1}]
