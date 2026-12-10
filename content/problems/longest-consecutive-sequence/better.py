# Better: sort, then scan neighbouring values
# Time: O(n log n)
# Space: O(n) for the sorted copy


def solve(nums):
    if not nums:
        return 0
    vals = sorted(nums)
    best = run = 1
    for i in range(1, len(vals)):
        if vals[i] == vals[i - 1]:
            continue
        if vals[i] == vals[i - 1] + 1:
            run += 1
        else:
            run = 1
        best = max(best, run)
    return best


# ---- cases ----
cases = [{'input': {'nums': [9, 1, 4, 7, 3, 2, 8]}, 'expected': 4},
 {'input': {'nums': [5, 5, 6, 20]}, 'expected': 2},
 {'input': {'nums': []}, 'expected': 0}]
