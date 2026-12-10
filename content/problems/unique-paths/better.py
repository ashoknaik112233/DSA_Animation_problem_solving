# Better: one row of the DP table, updated m times
# Time: O(m * n)
# Space: O(n)


def solve(m, n):
    row = [1] * n
    for _ in range(1, m):
        for c in range(1, n):
            row[c] += row[c - 1]
    return row[-1]


# ---- cases ----
cases = [{'input': {'m': 3, 'n': 4}, 'expected': 10},
 {'input': {'m': 1, 'n': 5}, 'expected': 1},
 {'input': {'m': 3, 'n': 3}, 'expected': 6}]
