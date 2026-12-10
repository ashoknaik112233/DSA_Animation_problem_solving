# Optimal: binomial coefficient C(m + n - 2, m - 1)
# Time: O(min(m, n))
# Space: O(1)


def solve(m, n):
    k = min(m, n) - 1
    total = m + n - 2
    result = 1
    for i in range(1, k + 1):
        result = result * (total - k + i) // i
    return result


# ---- cases ----
cases = [{'input': {'m': 3, 'n': 4}, 'expected': 10},
 {'input': {'m': 1, 'n': 5}, 'expected': 1},
 {'input': {'m': 3, 'n': 3}, 'expected': 6}]
