# Brute force: count running meetings at every time unit
# Time: O(n * T)
# Space: O(1)


def solve(intervals):
    if not intervals:
        return 0
    first = min(s for s, e in intervals)
    last = max(e for s, e in intervals)
    best = 0
    for t in range(first, last):
        running = sum(1 for s, e in intervals if s <= t < e)
        best = max(best, running)
    return best


# ---- cases ----
cases = [{'input': {'intervals': [[1, 5], [2, 6], [4, 9], [7, 8]]}, 'expected': 3},
 {'input': {'intervals': [[3, 4]]}, 'expected': 1},
 {'input': {'intervals': [[1, 3], [3, 5]]}, 'expected': 1}]
