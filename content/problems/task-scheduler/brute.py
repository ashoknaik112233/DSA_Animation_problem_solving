# Brute force: simulate tick by tick, scan every task type
# Time: O(T * 26), T = total time
# Space: O(26)


def solve(tasks, n):
    left = {}
    for t in tasks:
        left[t] = left.get(t, 0) + 1
    ready_at = {t: 0 for t in left}
    time = 0
    while any(left.values()):
        best = None
        for t in left:
            if left[t] > 0 and ready_at[t] <= time and (best is None or left[t] > left[best]):
                best = t
        if best is not None:
            left[best] -= 1
            ready_at[best] = time + n + 1
        time += 1
    return time


# ---- cases ----
cases = [{'input': {'tasks': ['A', 'A', 'A', 'B', 'B', 'C'], 'n': 2}, 'expected': 7},
 {'input': {'tasks': ['A', 'B', 'A'], 'n': 0}, 'expected': 3},
 {'input': {'tasks': ['X', 'X', 'X', 'Y', 'Y', 'Y'], 'n': 3}, 'expected': 10}]
