# Optimal: greedy, keep the talk that ends first
# Time: O(n log n)
# Space: O(1) extra


def solve(intervals):
    removed = 0
    last_end = float("-inf")
    for lo, hi in sorted(intervals, key=lambda iv: iv[1]):
        if lo >= last_end:
            last_end = hi
        else:
            removed += 1
    return removed


# ---- cases ----
cases = [{'input': {'intervals': [[1, 4], [2, 3], [3, 5], [6, 7]]}, 'expected': 1},
 {'input': {'intervals': [[1, 2], [1, 2], [1, 2]]}, 'expected': 2},
 {'input': {'intervals': [[1, 2], [3, 4]]}, 'expected': 0}]
