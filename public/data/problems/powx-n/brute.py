# Brute force: multiply |n| times
# Time: O(n)
# Space: O(1)


def solve(x, n):
    result = 1.0
    for _ in range(abs(n)):
        result *= x
    return result if n >= 0 else 1 / result


# ---- cases ----
cases = [{'input': {'x': 3.0, 'n': 5}, 'expected': 243.0},
 {'input': {'x': 2.0, 'n': -2}, 'expected': 0.25},
 {'input': {'x': 0.5, 'n': 0}, 'expected': 1.0}]
