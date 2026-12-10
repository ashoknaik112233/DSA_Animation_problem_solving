# Brute force: largest non-overlapping subset by trying them all
# Time: O(2^n * n log n)
# Space: O(n)


def solve(intervals):
    n = len(intervals)
    best = 0
    for mask in range(1 << n):
        chosen = sorted(intervals[i] for i in range(n) if mask >> i & 1)
        if all(chosen[i][1] <= chosen[i + 1][0] for i in range(len(chosen) - 1)):
            best = max(best, len(chosen))
    return n - best


# ---- cases ----
cases = [{'input': {'intervals': [[1, 4], [2, 3], [3, 5], [6, 7]]}, 'expected': 1},
 {'input': {'intervals': [[1, 2], [1, 2], [1, 2]]}, 'expected': 2},
 {'input': {'intervals': [[1, 2], [3, 4]]}, 'expected': 0}]
