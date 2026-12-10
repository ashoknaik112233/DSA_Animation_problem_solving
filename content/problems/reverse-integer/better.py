# Better: pop digits, check the range at the end
# Time: O(d)
# Space: O(1)


def solve(x):
    sign = -1 if x < 0 else 1
    x = abs(x)
    result = 0
    while x:
        x, digit = divmod(x, 10)
        result = result * 10 + digit
    result *= sign
    return result if -2 ** 31 <= result <= 2 ** 31 - 1 else 0


# ---- cases ----
cases = [{'input': {'x': 1200}, 'expected': 21},
 {'input': {'x': -345}, 'expected': -543},
 {'input': {'x': 2147483647}, 'expected': 0}]
