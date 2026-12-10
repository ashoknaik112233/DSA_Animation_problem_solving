# Optimal: pop digits, check the limit before each step
# Time: O(d)
# Space: O(1)
LIMIT = 2 ** 31 - 1


def solve(x):
    sign = -1 if x < 0 else 1
    x = abs(x)
    bound = LIMIT if sign > 0 else LIMIT + 1
    result = 0
    while x:
        x, digit = divmod(x, 10)
        if result > (bound - digit) // 10:
            return 0
        result = result * 10 + digit
    return sign * result


# ---- cases ----
cases = [{'input': {'x': 1200}, 'expected': 21},
 {'input': {'x': -345}, 'expected': -543},
 {'input': {'x': 2147483647}, 'expected': 0}]
