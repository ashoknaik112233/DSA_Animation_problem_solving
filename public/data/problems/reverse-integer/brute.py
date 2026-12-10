# Brute force: reverse the digit string
# Time: O(d)
# Space: O(d)


def solve(x):
    sign = -1 if x < 0 else 1
    value = sign * int(str(abs(x))[::-1])
    return value if -2 ** 31 <= value <= 2 ** 31 - 1 else 0


# ---- cases ----
cases = [{'input': {'x': 1200}, 'expected': 21},
 {'input': {'x': -345}, 'expected': -543},
 {'input': {'x': 2147483647}, 'expected': 0}]
