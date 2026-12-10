# Optimal: set lookups, count only from the start of each run
# Time: O(n)
# Space: O(n)


def solve(nums):
    seen = set(nums)
    best = 0
    for x in seen:
        if x - 1 in seen:
            continue
        length = 1
        while x + length in seen:
            length += 1
        best = max(best, length)
    return best


# ---- cases ----
cases = [{'input': {'nums': [9, 1, 4, 7, 3, 2, 8]}, 'expected': 4},
 {'input': {'nums': [5, 5, 6, 20]}, 'expected': 2},
 {'input': {'nums': []}, 'expected': 0}]
