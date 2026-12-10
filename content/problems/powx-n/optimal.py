# Optimal: iterative binary exponentiation
# Time: O(log n)
# Space: O(1)


def solve(x, n):
    if n < 0:
        x, n = 1 / x, -n
    result = 1.0
    while n:
        if n & 1:
            result *= x
        x *= x
        n >>= 1
    return result


# ---- cases ----
cases = [{'input': {'x': 3.0, 'n': 5}, 'expected': 243.0},
 {'input': {'x': 2.0, 'n': -2}, 'expected': 0.25},
 {'input': {'x': 0.5, 'n': 0}, 'expected': 1.0}]
