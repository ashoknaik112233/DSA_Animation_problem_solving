# Better: recursive halving of the exponent
# Time: O(log n)
# Space: O(log n) recursion


def solve(x, n):
    def power(base, e):
        if e == 0:
            return 1.0
        half = power(base, e // 2)
        return half * half * (base if e % 2 else 1)

    return power(x, n) if n >= 0 else 1 / power(x, -n)


# ---- cases ----
cases = [{'input': {'x': 3.0, 'n': 5}, 'expected': 243.0},
 {'input': {'x': 2.0, 'n': -2}, 'expected': 0.25},
 {'input': {'x': 0.5, 'n': 0}, 'expected': 1.0}]
