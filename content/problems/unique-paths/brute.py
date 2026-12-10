# Brute force: recursion that walks every path
# Time: O(2^(m + n))
# Space: O(m + n)


def solve(m, n):
    def paths(r, c):
        if r == 0 or c == 0:
            return 1
        return paths(r - 1, c) + paths(r, c - 1)

    return paths(m - 1, n - 1)


# ---- cases ----
cases = [{'input': {'m': 3, 'n': 4}, 'expected': 10},
 {'input': {'m': 1, 'n': 5}, 'expected': 1},
 {'input': {'m': 3, 'n': 3}, 'expected': 6}]
