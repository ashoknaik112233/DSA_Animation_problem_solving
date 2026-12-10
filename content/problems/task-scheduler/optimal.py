# Optimal: counting formula from the most frequent task
# Time: O(N)
# Space: O(26)


def solve(tasks, n):
    counts = {}
    for t in tasks:
        counts[t] = counts.get(t, 0) + 1
    top = max(counts.values())
    ties = sum(1 for c in counts.values() if c == top)
    return max(len(tasks), (top - 1) * (n + 1) + ties)


# ---- cases ----
cases = [{'input': {'tasks': ['A', 'A', 'A', 'B', 'B', 'C'], 'n': 2}, 'expected': 7},
 {'input': {'tasks': ['A', 'B', 'A'], 'n': 0}, 'expected': 3},
 {'input': {'tasks': ['X', 'X', 'X', 'Y', 'Y', 'Y'], 'n': 3}, 'expected': 10}]
